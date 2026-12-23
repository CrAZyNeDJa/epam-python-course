# You shouldn't change  name of function or their arguments
# but you can change content of the initial functions.
from argparse import ArgumentParser
from html import unescape
from json import dumps
from typing import Dict, List, Optional, Sequence
import xml.etree.ElementTree as ET

import requests


class UnhandledException(Exception):
    pass


class RSSParseError(Exception):
    """Raised when the XML document is not a valid RSS feed."""
    pass


CHANNEL_FIELDS = [
    ("title", "Feed"),
    ("link", "Link"),
    ("lastBuildDate", "Last Build Date"),
    ("pubDate", "Publish Date"),
    ("language", "Language"),
    ("category", "Categories"),
    ("managingEditor", "Editor"),
    ("description", "Description"),
]

ITEM_FIELDS = [
    ("title", "Title"),
    ("author", "Author"),
    ("pubDate", "Published"),
    ("link", "Link"),
    ("category", "Categories"),
    ("description", None),
]


def _text(element: ET.Element, tag: str) -> Optional[str]:
    """Return the unescaped, stripped text of the first child tag, or None."""
    child = element.find(tag)
    if child is None or child.text is None:
        return None
    return unescape(child.text.strip())


def _categories(element: ET.Element) -> List[str]:
    """Return the texts of all <category> children."""
    return [unescape(c.text.strip()) for c in element.findall("category") if c.text]


def _collect(element: ET.Element, fields) -> Dict:
    """Collect the present fields of an element into an ordered dict."""
    data = {}
    for tag, _ in fields:
        if tag == "category":
            value = _categories(element)
        else:
            value = _text(element, tag)
        if value:
            data[tag] = value
    return data


def _format_console(data: Dict, fields) -> List[str]:
    """Format collected fields as 'Label: value' lines (description of items goes last, unlabeled)."""
    lines = []
    for tag, label in fields:
        if tag not in data:
            continue
        value = data[tag]
        if tag == "category":
            value = ", ".join(value)
        if label is None:
            lines.extend(["", value])
        else:
            lines.append(f"{label}: {value}")
    return lines


def rss_parser(
    xml: str,
    limit: Optional[int] = None,
    json: bool = False,
) -> List[str]:
    """
    RSS parser.

    Args:
        xml: XML document as a string.
        limit: Number of the news to return. if None, returns all news.
        json: If True, format output as JSON.

    Returns:
        List of strings.
        Which then can be printed to stdout or written to file as a separate lines.

    Examples:
        >>> xml = ('<rss><channel><title>Some RSS Channel</title><link>https://some.rss.com</link>'
        ...        '<description>Some RSS Channel</description></channel></rss>')
        >>> rss_parser(xml)
        ["Feed: Some RSS Channel",
        "Link: https://some.rss.com"]
        >>> print("\\n".join(rss_parser(xmls)))
        Feed: Some RSS Channel
        Link: https://some.rss.com
    """
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as error:
        raise RSSParseError(f"Invalid XML: {error}")

    channel = root.find("channel")
    if channel is None:
        raise RSSParseError("No <channel> element found")

    channel_data = _collect(channel, CHANNEL_FIELDS)
    items = channel.findall("item")
    if limit is not None:
        items = items[:limit]
    items_data = [_collect(item, ITEM_FIELDS) for item in items]

    if json:
        result = dict(channel_data)
        if items_data:
            result["items"] = items_data
        return [dumps(result, indent=2, ensure_ascii=False)]

    lines = _format_console(channel_data, CHANNEL_FIELDS)
    for item_data in items_data:
        lines.append("")
        lines.extend(_format_console(item_data, ITEM_FIELDS))
    return lines


def main(argv: Optional[Sequence] = None):
    """
    The main function of your task.
    """
    parser = ArgumentParser(
        prog="rss_reader",
        description="Pure Python command-line RSS reader.",
    )
    parser.add_argument("source", help="RSS URL", type=str, nargs="?")
    parser.add_argument(
        "--json", help="Print result as JSON in stdout", action="store_true"
    )
    parser.add_argument(
        "--limit", help="Limit news topics if this parameter provided", type=int
    )

    args = parser.parse_args(argv)
    xml = requests.get(args.source).text
    try:
        print("\n".join(rss_parser(xml, args.limit, args.json)))
        return 0
    except Exception as e:
        raise UnhandledException(e)


if __name__ == "__main__":
    main()