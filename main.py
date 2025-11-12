def main():
    for i in range(1, 6, 1):
        print("*" * i)

    for i in range(1, 6, 1):
        print("* " * i)

    print()

    for i in range(1, 6, 1):
        print("* " * (6 - i))

    print()

    for i in range(1, 6, 1):
        print(" " * (2 * (5 - i)), "* " * i, sep="")  # fix the leading space ughhhhhh

    print()

    for i in range(1, 7, 1):
        print(" " * (6 - i), "* " * i, sep="")

    print()

    # for i in range(1, 7, 1):
    #     print("  " * (6 - i), end="")

    #     for j in range(i):
    #         print("* ", end="")

    #     print()

    for i in range(1, 7, 1):
        print("*" * i)

    print()

    # print(" " * 5, "*" * 1, " " * 0, "*" * 0, sep="")

    # print(" " * 4, "*" * 1, " " * 1, "*" * 1, sep="")
    # print(" " * 3, "*" * 1, " " * 3, "*" * 1, sep="")
    # print(" " * 2, "*" * 1, " " * 5, "*" * 1, sep="")
    # print(" " * 1, "*" * 1, " " * 7, "*" * 1, sep="")

    # print(" " * 0, "* " * 6, " " * 0, "*" * 0, sep="")
    # #                ^

    # print()

    print(" " * 6, "*" * 1, " " * 0, "*" * 0, sep="")

    space = 1
    for i in range(1, 6, 1):
        print(" " * (6 - i), "*" * 1, " " * space, "*" * 1, sep="")
        space += 2

    print(" " * 0, "* " * 6, " " * 0, "*" * 1, sep="")
    #                ^

    print("the above is jaaaaaaank")

    # num = 1
    # for row in range(1, 10, 1):
    #     for col in range(row):
    #         print(num, end=" ")
    #         num += 1
    #     print()

    for i in range(1, 6, 1):
        print(f"{i} " * i)

    bingle = 1
    for i in range(1, 8, 1):
        for j in range(1, i, 1):
            print(f"{bingle} ", end="")
            bingle += 1
        print()

    # the example for the above is just wrong i think

    bingle = 1
    for i in range(1, 8, 1):
        print(" " * (8 - i), end="")
        for j in range(1, i, 1):
            print(f"{bingle} ", end="")
            bingle += 1
        print()

    # again it doesn't work because of the two digit numbers, is that supposed to be a special case? count the digits?

    # print()

    # for i in range(1, 16, 1):
    #     print(" " * (i - 2), "*" * (6 - (i - 1)), sep="")
    # for i in range(1, 16, 1):
    #     print(" " * (6 - i), "*" * i, sep="")

    # print()

    # #### i fix layter


if __name__ == "__main__":
    main()
