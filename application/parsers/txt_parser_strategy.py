"""
Txt File Parser Strategy
=============================

Module path:
    src/application/parsers/txt_parser_strategy.py

Summary:
    ParserStrategy implementation for txt files submissions. Txt files submissions are generally used
    to convey a message to the host(s).

Responsibilities:
    - Produce a TxtFile object with default run_time=0
"""

from domain.entities import TxtFile
from .parser_strategy import ParserStrategy


class TxtParserStrategy(ParserStrategy):
    """
    Concrete ParserStrategy for .txt files.

    supports(): accepts any txt file
    parse(): returns a TxtFile object
    """

    def supports(self, file_bytes: bytes) -> bool:
        """
        Check whether it is indeed a text file.
        Empty files are accepted.

        Args:
            file_bytes (bytes): raw file content

        Returns:
            bool: True if the content decodes as UTF-8, False otherwise
        """
        try:
            file_bytes.decode("utf-8")
        except UnicodeDecodeError:
            return False
        return True

    def parse(self, file_bytes: bytes, uploaded_at: int) -> TxtFile:
        """
        Parse the Txt file into a TxtFile domain object.

        Args:
            file_bytes (bytes): raw file content
            uploaded_at (int): UNIX timestamp when file was received

        Returns:
            TxtFile: with run_time=0.0
        """
        return TxtFile(
            path="",
            uploaded_at=uploaded_at,
        )
