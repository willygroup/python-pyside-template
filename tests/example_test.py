import unittest

from tests.commons import TestData, prepare_env, restore_env

from myproject.error_mod import DataError
from myproject.example_mod import Example

function1_dataset = [
    TestData("function1_ok_1", True, (3, 5), (8,)),
    TestData("function1_ok_2", True, (2.42, 42.1), (44,)),
    TestData("function1_ok_3", True, (-7, 7), (0,)),
    TestData("function1_ko_1", True, ("5", 7), (12,)),
]

function2_dataset = [
    TestData("function2_ok_1", True, (120, 3), (40,)),
    TestData("function2_ok_2", True, (100.2, 50.1), (2,)),
    TestData("function2_ok_3", True, (-42, 42), (-1,)),
    TestData("function2_ko_1", False, (100, 0), (DataError, "Division by zero!")),
]


class TestExampleModule(unittest.TestCase):
    def test_init_example_without_args(self) -> None:

        tmp_dirs = prepare_env("test_init_example")
        try:
            example = Example()

            self.assertEqual(example.value, 0)

        except (Exception,) as e:
            print(e)
            self.fail()

        finally:
            restore_env(tmp_dirs)

    def test_init_example_with_args(self) -> None:

        tmp_dirs = prepare_env("test_init_example")
        try:
            example = Example(42)

            self.assertEqual(example.value, 42)

        except (Exception,) as e:
            print(e)
            self.fail()

        finally:
            restore_env(tmp_dirs)

    def test_function_1(self) -> None:
        try:
            for data in function1_dataset:
                print(f"Testing: {data.name}")
                example = Example(42)
                result = example.function_1(*data.params)
                self.assertEqual(result, *data.expected)
        except (Exception,) as e:
            print(e)
            self.fail()

    def test_function_2(self) -> None:
        try:
            for data in function2_dataset:
                print(f"Testing: {data.name}")
                example = Example(42)
                if data.outcome:
                    result = example.function_2(*data.params)
                    self.assertEqual(result, *data.expected)
                else:
                    with self.assertRaises(data.expected[0]) as message:
                        _var = example.function_2(*data.params)
                    self.assertTrue(data.expected[1] in message.exception.args)
        except (Exception,) as e:
            print(e)
            self.fail()


if __name__ == "__main__":
    unittest.main()
