import unittest
from main import validate_records, search_records
class ArchiveTests(unittest.TestCase):
 def setUp(self): self.rows=[{"accession":"A-1","box":"B01","folder":"F02","title":"Oral history interview","start_date":"1980-01-01","end_date":"1980-01-02"}]
 def test_valid(self): self.assertEqual(validate_records(self.rows),[])
 def test_search(self): self.assertEqual(len(search_records(self.rows,"ORAL HISTORY")),1)
 def test_duplicate(self): self.assertTrue(any("duplicate" in x["issue"] for x in validate_records(self.rows*2)))
 def test_invalid_date(self): self.assertTrue(any(x["field"]=="date_range" for x in validate_records([dict(self.rows[0],start_date="yesterday")])))
 def test_empty_query(self):
  with self.assertRaises(ValueError): search_records(self.rows," ")
if __name__=="__main__": unittest.main()
