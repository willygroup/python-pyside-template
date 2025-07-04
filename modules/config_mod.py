'''Module that handles the configuration.'''

# pylint:  disable=broad-except, missing-function-docstring
import json
import sys
import traceback
from types import SimpleNamespace

from modules.paths import Paths


class Config:  # pylint: disable=broad-except

    '''Class used to handle the configuration'''

    def create_json_default_config(self):
        '''Create default config file'''
        config_data = {
            "language": "en",
            "datas": {
                "data1": 100,
                "data2": 200
            }
        }

        with open(self.config_file, mode="w+", encoding="utf-8") as write_file:
            try:
                json.dump(config_data, write_file)
                write_file.close()
                return True
            except (Exception,) as e:
                print(e)
                return False

    def load_config(self):

        with open(self.config_file, mode='r', encoding="utf-8") as f:

            try:
                data = f.read()
                self.data = json.loads(
                    data, object_hook=lambda d: SimpleNamespace(**d))
                f.close()

            except FileNotFoundError:
                # Create the default config
                self.create_json_default_config()
            except Exception:
                # print a not handled exception
                print(traceback.format_exception(*sys.exc_info()))
                raise  # reraises the exception

    def __init__(self, filename: str = "") -> None:
        # Load the configuration from file or create a new standard one
        if filename.strip() == "":
            self.config_file = Paths.file("config.json")
        else:
            self.config_file = Paths.file(filename)
        self.load_config()
