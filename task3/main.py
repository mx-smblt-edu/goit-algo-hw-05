from timeit import timeit

import rich
from rich.table import Table

from boyer_moore_search import boyer_moore_search
from knuth_morris_pratt_search import knuth_morris_pratt_search
from rabin_karp_search import rabin_karp_search

BOYER_MOORE = "boyer_moore"
KNUTH_MORRIS_PRATT = "knuth_morris_pratt"
RABIN_KARP = "rabin_karp"


def search(text: str, substring: str, number: int) -> dict[str, str]:
    time_boyer_moore_search = timeit(
        lambda: boyer_moore_search(text, substring),
        number=number
    )
    time_knuth_morris_pratt_search = timeit(
        lambda: knuth_morris_pratt_search(text, substring),
        number=number
    )
    time_rabin_karp_search = timeit(
        lambda: rabin_karp_search(text, substring),
        number=number
    )
    return {
        BOYER_MOORE: str(round(time_boyer_moore_search * 1000 / number, 5)),
        KNUTH_MORRIS_PRATT: str(round(time_knuth_morris_pratt_search * 1000 / number, 5)),
        RABIN_KARP: str(round(time_rabin_karp_search * 1000 / number, 5)),
    }


def main():
    table = Table(show_header=True)
    table.add_column("Article", justify="left", no_wrap=True)
    table.add_column("Substring", justify="center", no_wrap=True)
    table.add_column("Boyer Moore (ms)", justify="right", no_wrap=True)
    table.add_column("Knuth Morris Pratt (ms)", justify="right", no_wrap=True)
    table.add_column("Rabin Karp (ms)", justify="right", no_wrap=True)

    non_existing_substring = "підрядок з текстом котрий не існує"
    len_non_existing_substring = len(non_existing_substring)
    first_article = "article1.txt"
    with open(first_article, 'r', encoding='utf-8') as file:
        first_text = file.read()
        len_first_text = len(first_text)

        existing_substring_for_first_text = "/textbooks/95351/522264/index.html"
        len_existing_substring_for_first_text = len(existing_substring_for_first_text)
        times = search(first_text, existing_substring_for_first_text, 10)
        table.add_row(
            first_article + f" ({len_first_text} chars)",
            "existing" + f" ({len_existing_substring_for_first_text} chars)",
            str(times[BOYER_MOORE]),
            str(times[KNUTH_MORRIS_PRATT]),
            str(times[RABIN_KARP]),
        )
        times = search(first_text, non_existing_substring, 10)
        table.add_row(
            first_article + f" ({len_first_text} chars)",
            "non-existing" + f" ({len_non_existing_substring} chars)",
            str(times[BOYER_MOORE]),
            str(times[KNUTH_MORRIS_PRATT]),
            str(times[RABIN_KARP]),
        )
        table.add_section()

    second_article = "article2.txt"
    with open(second_article, 'r', encoding='utf-8') as file:
        second_text = file.read()
        len_second_text = len(second_text)
        existing_substring_for_second_text = "Часть 1. М.: Вильямс. 2013. 960 с."
        len_existing_substring_for_second_text = len(existing_substring_for_second_text)
        times = search(second_text, existing_substring_for_second_text, 10)
        table.add_row(
            second_article + f" ({len_second_text} chars)",
            "existing" + f" ({len_existing_substring_for_second_text} chars)",
            str(times[BOYER_MOORE]),
            str(times[KNUTH_MORRIS_PRATT]),
            str(times[RABIN_KARP]),
        )
        times = search(second_text, non_existing_substring, 10)
        table.add_row(
            second_article + f" ({len_second_text} chars)",
            "non-existing" + f" ({len_non_existing_substring} chars)",
            str(times[BOYER_MOORE]),
            str(times[KNUTH_MORRIS_PRATT]),
            str(times[RABIN_KARP]),
        )
        table.add_section()

    rich.print(table)


if __name__ == '__main__':
    main()
