from src import Parameter, FunctionDefinition, definition_parser


def main():
    defs: list[FunctionDefinition] | None = None
    try:
        defs = definition_parser()
    except KeyError as e:
        print(f"Key Error: {e}")
    except AttributeError as e:
        print(f"Attribute Error: {e}")
    print(defs)


if __name__ == "__main__":
    main()
