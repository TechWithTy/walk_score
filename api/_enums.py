from enum import Enum


class ResponseFormat(str, Enum):
    json = "json"
    xml = "xml"


class ScoreType(str, Enum):
    walk = "walk"
    transit = "transit"
    bike = "bike"