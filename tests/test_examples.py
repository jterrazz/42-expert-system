import pytest
from os import listdir
from os.path import isfile, join

from main import resolve_lines
from expert_system.parser.Parser import ESParser
from expert_system.Tree import NPITree


def get_all_files(path):
    return [f for f in listdir(path) if isfile(join(path, f))]


good_results = [
    ("and.txt", [True, False]),
    ("and_in_conclusions.txt", [True, True, True, True, True]),
    ("AND_LIST", [False]),
    ("AND_OR", [True]),
    ("BI_IF", [True, True]),
    ("comments.txt", [True, True, True]),
    ("double_implies.txt", [True, True, True]),
    ("easy_test.txt", [True, True, False]),
    ("empty_init_test.txt", [False, True, True]),
    ("error_0.txt", ["ERROR"]),
    ("error_1.txt", ["ERROR"]),
    ("HAfffff_.txt", [True, True, False, True]),
    ("hard_imply_2.txt", [True]),
    ("HARDDDDDER_.txt", [True, True, True, True]),
    ("imply_and.txt", [True]),
    ("just_a_test.txt", [False]),
    ("just_a_test2.txt", [False]),
    ("mix.txt", [True, False, False, True, True, False]),
    ("mix2.txt", [True]),
    ("multiple_initial_facts.txt", [True, False]),
    ("multiple_initial_facts2.txt", [False, False]),
    ("multiple_initial_facts3.txt", [False, False]),
    ("multiple_initial_facts4.txt", [False, True]),
    ("multiple_initial_facts5.txt", [False, False]),
    ("multiple_initial_facts6.txt", [True, True]),
    ("NEGATION_SIMPLE_1", [True]),
    ("NEGATION_SIMPLE_2", ["ERROR"]),
    ("NEGATION_SIMPLE_3", [True]),
    ("NEGATION_SIMPLE_4", [True]),
    ("no_initial_facts1.txt", [False]),
    ("no_initial_facts2.txt", [False]),
    ("not.txt", [False, True]),
    ("or.txt", [True, True]),
    ("parentheses_test.txt", [True, True, True, True]),
    ("parenthesis.txt", [True, False, False, True, True, True]),
    ("raise_me_daddy.txt", ["ERROR"]),
    ("test_blyat.txt", [True]),
    ("test_blyat1.txt", [True]),
    ("test_neg_3333.txt", [False]),
    ("test_parents_priority.txt", [True]),
    ("test_parents_priority2.txt", [True]),
    ("test_not", [False]),
    ("test_slack1", [False]),
    ("test_slack2", [False]),
    ("test_slack3", [False]),
    ("test_slack4", [False]),
    ("xor.txt", [False, True, True, False]),
]


@pytest.mark.parametrize('input, expected', good_results)
def test_good_files(input, expected):
    with open("./tests/_examples/good_files/" + input) as f:
        file_lines = f.readlines(1000)

    parser = ESParser(file_lines)
    tree = NPITree(parser.structured_rules, parser.facts, parser.queries)

    i = 0
    for query in parser.queries:
        if expected[i] == "ERROR":
            try:
                tree.resolve_query(query)
            except:
                pass
                continue
            assert False
        else:
            assert tree.resolve_query(query) == expected[i]
        i += 1


bad_files_path = "./tests/_examples/bad_files"
bad_files = sorted(get_all_files(bad_files_path))


@pytest.mark.parametrize('name', bad_files)
def test_example_files(name):
    with open(join(bad_files_path, name), encoding="utf-8") as f:
        if name == "bash":
            with pytest.raises(UnicodeDecodeError):
                f.read()
            return
        file_lines = f.readlines()

    if name == "INVALID_FOR_TESTS_2":
        # C is true, so A | C implies D even with the B <=> D rule.
        assert resolve_lines(ESParser(file_lines)) == {"D": True}
        return

    with pytest.raises(BaseException) as error:
        resolve_lines(ESParser(file_lines))
    assert type(error.value) is BaseException
