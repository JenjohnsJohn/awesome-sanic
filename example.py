def tags(values):
    return list(dict.fromkeys(v for v in values if v))


if __name__ == "__main__":
    assert tags(["red", "blue", "red"]) == ["red", "blue"]
    assert tags([""]) == []
    assert tags([]) == []
    print("All examples passed")
