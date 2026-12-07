def main():
    # Create and print a list named fruit.
    fruit_list = ["pear", "banana", "apple", "mango"]
    print(f"original: {fruit_list}")

    # 3
    fruit_list.reverse()
    print(f"reversed: {fruit_list}")
    # 4
    fruit_list.append("orange")
    print(f"append orange: {fruit_list}")

    # 5
    fruit_list.insert(fruit_list.index("apple"), "cherry")
    print(f"insert cherry: {fruit_list}")

    # 6
    fruit_list.remove("banana")
    print(f"remove banana: {fruit_list}")

    # 7
    print(f"pop {fruit_list.pop()}: {fruit_list}")

    # 8
    fruit_list.sort()
    print(f"sorted: {fruit_list}")

    #9
    fruit_list.clear()
    print(f"cleared: {fruit_list}")

if __name__ == "__main__":
    main()