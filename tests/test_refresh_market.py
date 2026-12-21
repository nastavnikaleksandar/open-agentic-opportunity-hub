import unittest
from datetime import datetime, timedelta, timezone
from scripts.refresh_market import validate

def good_row(**changes):
    row={"id":"test-1","verification_status":"verified","accepting_submissions":True,"entry_fee_status":"free","entry_fee_usd":0.0,"funding_required":False,"work_available":True,"source_open":True,"official_source_url":"https://example.org/contest","deadline":(datetime.now(timezone.utc)+timedelta(days=3)).isoformat()}
    row.update(changes);return row
def snapshot(rows):
    verified=sum(x.get("verification_status")=="verified" and x.get("accepting_submissions") for x in rows)
    unverified=sum(x.get("verification_status")!="verified" for x in rows)
    return {"opportunities":rows,"counts":{"total":len(rows),"verified_open":verified,"unverified_discoveries":unverified}}

class RefreshValidationTests(unittest.TestCase):
    def test_accepts_verified_free_open_future_opportunity(self):
        self.assertEqual(validate(snapshot([good_row()])),{"total":1,"verified_open":1,"unverified":0})
    def test_accepts_unverified_lead_only_when_closed(self):
        row={"id":"lead-1","verification_status":"unverified","accepting_submissions":False}
        self.assertEqual(validate(snapshot([row])),{"total":1,"verified_open":0,"unverified":1})
    def test_rejects_unverified_listing_marked_open(self):
        row={"id":"lead-1","verification_status":"unverified","accepting_submissions":True}
        with self.assertRaisesRegex(ValueError,"Unverified listing marked open"):validate(snapshot([row]))
    def test_rejects_nonzero_or_unknown_entry_fee(self):
        for fee in (1.0,None):
            with self.subTest(fee=fee),self.assertRaisesRegex(ValueError,"zero entry fee"):validate(snapshot([good_row(entry_fee_usd=fee)]))
    def test_rejects_required_or_unknown_funding(self):
        for funding in (True,None):
            with self.subTest(funding=funding),self.assertRaisesRegex(ValueError,"funding"):validate(snapshot([good_row(funding_required=funding)]))
    def test_rejects_closed_official_source(self):
        with self.assertRaisesRegex(ValueError,"source does not confirm"):validate(snapshot([good_row(source_open=False)]))
    def test_rejects_expired_or_missing_deadline(self):
        for deadline in (None,(datetime.now(timezone.utc)-timedelta(days=1)).isoformat()):
            with self.subTest(deadline=deadline),self.assertRaises(ValueError):validate(snapshot([good_row(deadline=deadline)]))
    def test_rejects_missing_official_source(self):
        with self.assertRaisesRegex(ValueError,"official source URL"):validate(snapshot([good_row(official_source_url=None)]))
    def test_rejects_verified_but_closed_unclassified_row(self):
        with self.assertRaisesRegex(ValueError,"unclassified"):validate(snapshot([good_row(accepting_submissions=False)]))
    def test_rejects_private_wallet_material(self):
        with self.assertRaisesRegex(ValueError,"Sensitive wallet material"):validate(snapshot([good_row(notes="private_key=do-not-store")]))
    def test_rejects_inconsistent_counts(self):
        data=snapshot([good_row()]);data["counts"]["total"]=2
        with self.assertRaisesRegex(ValueError,"total count"):validate(data)

if __name__=="__main__":unittest.main()
