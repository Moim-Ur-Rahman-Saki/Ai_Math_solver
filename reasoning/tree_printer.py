def print_tree(
    node,
    indent="",
):

    print(indent + node.name)

    for child in node.children:

        print_tree(
            child,
            indent + "   ",
        )