
from src.tools import calculator, web_search


def test_calculator():

    result = calculator.invoke({
        "expression": "100 * 25"
    })

    assert "2500" in result


def test_calculator_error():

    result = calculator.invoke({
        "expression": "10 / 0"
    })

    assert "error" in result.lower()


def test_web_search():

    result = web_search.invoke({
        "query": "Python programming language"
    })

    assert isinstance(result, str)
    assert len(result) > 0


if __name__ == "__main__":

    test_calculator()
    print("Calculator test passed!")

    test_calculator_error()
    print("Calculator error handling passed!")

    test_web_search()
    print("Web search test passed!")

    print("\nAll tests completed!")
