from collections import namedtuple

LogEntry = namedtuple("LogEntry", ["line_number", "conf_entry", "timestamp"])
LogEntry.__new__.__defaults__ = (None,)  # timestamp is optional


def parse(path, conf):
    entries, special_entries = [], []
    return entries, special_entries
