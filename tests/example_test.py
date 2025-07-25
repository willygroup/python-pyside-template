import unittest

from commons import prepare_env, restore_env

from modules.example_mod import Example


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


if __name__ == "__main__":
    unittest.main()
