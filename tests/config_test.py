# pylint: disable=import-error, disable=broad-except disable=missing-module-docstring, disable=missing-class-docstring, disable=missing-function-docstring
import shutil
import unittest
import os
from commons import get_test_dirname, prepare_env, restore_env
from modules.config_mod import Config
from modules.paths import Paths


class TestConfigodule(unittest.TestCase):

    def test_init_config_with_creation(self):

        tmp_dir = prepare_env("test_init_config_with_creation")

        config_file = Paths.file("not_existing_conf.json")

        try:
            _ = Config(config_file)
            self.assertTrue(os.path.isfile(config_file))

        except (Exception,) as e:
            print(e)
            self.fail()

        finally:
            restore_env(tmp_dir)

    def test_init_config_with_existing_config(self):

        tmp_dir = prepare_env("test_init_config_with_existing_config")

        src_config = os.path.join(get_test_dirname(), "files", "config.json")
        dest_config = Paths.file("config.json")

        shutil.copyfile(src_config, dest_config)

        try:
            self.assertTrue(os.path.isfile(dest_config))

            _ = Config(dest_config)

            self.assertTrue(os.path.isfile(dest_config))

        except (Exception,) as e:
            print(e)
            self.fail()

        finally:
            restore_env(tmp_dir)

    def test_load_config(self):

        tmp_dir = prepare_env("test_load_config")

        src_config_1 = os.path.join(get_test_dirname(), "files", "config.json")
        config_1 = Paths.file("config.json")

        src_config_2 = os.path.join(
            get_test_dirname(), "files", "config2.json")
        config_2 = Paths.file("config2.json")

        shutil.copyfile(src_config_1, config_1)
        shutil.copyfile(src_config_2, config_2)

        try:
            config = Config(config_1)
            self.assertEqual(config.data.language, 'en')
            self.assertEqual(config.data.datas.data1, 100)

            config.config_file = config_2
            config.load_config()

            self.assertEqual(config.data.language, 'it')
            self.assertEqual(config.data.datas.data1, 1000)
        except (Exception,) as e:
            print(e)
            self.fail()

        finally:
            restore_env(tmp_dir)


if __name__ == "__main__":
    unittest.main()
