def main():
  # Create and print a list named fruit.
  fruit_list = ["pear", "banana", "apple", "mango"]
  print(f"original: {fruit_list}")

  fruit_list.reverse()
  print(f"reversed: {fruit_list}")

  fruit_list.append("orange")
  print(f"append orange: {fruit_list}")
  index = fruit_list.index("apple")
  print(f"index of apple: {index}")
  fruit_list.insert(index, "cherry")
  print(f"insert cherry: {fruit_list}")


if __name__ == "__main__":
  main()
