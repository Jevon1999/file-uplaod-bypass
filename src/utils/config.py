# Configuration settings for the file upload bypass tool

import yaml
import json

class Config:
    def __init__(self, yaml_file, json_file):
        self.yaml_file = yaml_file
        self.json_file = json_file
        self.settings = {}
        self.payloads = {}

    def load_yaml(self):
        with open(self.yaml_file, 'r') as file:
            self.settings = yaml.safe_load(file)

    def load_json(self):
        with open(self.json_file, 'r') as file:
            self.payloads = json.load(file)

    def get_settings(self):
        return self.settings

    def get_payloads(self):
        return self.payloads

    def __str__(self):
        return f"Settings: {self.settings}, Payloads: {self.payloads}"