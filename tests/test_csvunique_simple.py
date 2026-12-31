import csv
import io
import unittest

from csvtools.csvunique_simple import main


class UniqueRowsTest(unittest.TestCase):
    def test_duplicate_headers_preserve_distinct_columns(self):
        source = io.StringIO('tag,tag\nred,x\nblue,x\nred,x\n')
        output = io.StringIO()
        main(',', source, output)
        self.assertEqual(list(csv.reader(io.StringIO(output.getvalue()))),
                         [['tag', 'tag'], ['red', 'x'], ['blue', 'x']])

    def test_empty_input(self):
        output = io.StringIO()
        main(',', io.StringIO(''), output)
        self.assertEqual(output.getvalue(), '')

    def test_tab_delimited_fields_and_blank_lines(self):
        source = io.StringIO('name\tnote\n\nAlice\t"x\ty"\nAlice\t"x\ty"\n')
        output = io.StringIO()
        main('\t', source, output)
        self.assertEqual(list(csv.reader(io.StringIO(output.getvalue()), delimiter='\t')),
                         [['name', 'note'], ['Alice', 'x\ty']])
