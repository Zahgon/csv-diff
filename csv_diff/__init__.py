import csv
from dictdiffer import diff
import json
import hashlib


def load_csv(fp, key=None, dialect=None):
    pass


def load_json(fp, key=None):
    pass


def _simplify_json_row(r, common_keys):
    # Convert list/dict values into JSON serialized strings
    pass


def compare(previous, current, show_unchanged=False):
    pass


def human_text(result, key=None, singular=None, plural=None, current=None, extras=None):
    pass


def human_row(row, prefix=""):
    pass


def human_extras(row, extras):
    pass
