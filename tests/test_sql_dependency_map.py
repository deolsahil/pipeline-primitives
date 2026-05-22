import unittest

from projects.sql_dependency_map.sql_dependency_map import parse_dependencies, to_mermaid


class SqlDependencyMapTest(unittest.TestCase):
    def test_parses_create_table_sources(self):
        target, sources = parse_dependencies(
            """
            create table mart.orders as
            select * from raw.orders o
            join raw.customers c on c.id = o.customer_id
            """
        )

        self.assertEqual(target, "mart.orders")
        self.assertEqual(sources, ["raw.customers", "raw.orders"])

    def test_mermaid_output(self):
        chart = to_mermaid({"x.sql": {"target": "mart.orders", "sources": ["raw.orders"]}})

        self.assertIn('"raw.orders" --> "mart.orders"', chart)


if __name__ == "__main__":
    unittest.main()

