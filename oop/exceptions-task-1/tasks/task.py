class Pagination:
    """Split a text into pages with a fixed number of symbols per page."""

    def __init__(self, data, items_on_page):
        self.data = data
        self.items_on_page = items_on_page
        self.pages = [data[i:i + items_on_page]
                      for i in range(0, len(data), items_on_page)]

    @property
    def item_count(self):
        """Return the total number of symbols in the text."""
        return len(self.data)

    @property
    def page_count(self):
        """Return the number of pages."""
        return len(self.pages)

    def _check_page(self, page_number):
        """Raise an exception if the page does not exist."""
        if not 0 <= page_number < self.page_count:
            raise Exception('Invalid index. Page is missing.')

    def count_items_on_page(self, page_number):
        """Return the number of symbols on the given page."""
        self._check_page(page_number)
        return len(self.pages[page_number])

    def find_page(self, data):
        """Return the sorted list of pages that contain (part of) the given text."""
        found = set()
        start = self.data.find(data)
        while start != -1:
            end = start + len(data) - 1
            for page in range(start // self.items_on_page,
                              end // self.items_on_page + 1):
                found.add(page)
            start = self.data.find(data, start + 1)
        if not found:
            raise Exception(f"'{data}' is missing on the pages")
        return sorted(found)

    def display_page(self, page_number):
        """Return the text of the given page."""
        self._check_page(page_number)
        return self.pages[page_number]