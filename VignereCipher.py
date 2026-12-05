def generate_key(msg, key):
     key = "".join(char for char in key.upper() if char.isascii() and char.isalpha())
     if not key:
          raise ValueError("The key must contain at least one letter (A-Z).")

     repeated_key = ""
     index = 0

     for char in msg:
          if char.isascii() and char.isalpha():
               repeated_key += key[index % len(key)]
               index += 1
          else:
               repeated_key += " "

     return repeated_key


def encrypt(msg, key):
     repeated_key = generate_key(msg, key)
     result = ""

     for i in range(len(msg)):
          char = msg[i]

          if char.isascii() and char.isalpha():
               p = ord(char.upper()) - ord('A')
               k = ord(repeated_key[i]) - ord('A')

               c = (p + k) % 26

               if char.isupper():
                    result += chr(c + ord('A'))
               else:
                    result += chr(c + ord('a'))
          else:
               result += char
     return result

def decrypt(msg, key):
     repeated_key = generate_key(msg, key)
     result = ""

     for i in range(len(msg)):
          char = msg[i]

          if char.isascii() and char.isalpha():
               c = ord(char.upper()) - ord('A')
               k = ord(repeated_key[i]) - ord('A')

               p = (c - k) % 26

               if char.isupper():
                    result += chr(p + ord('A'))
               else:
                    result += chr(p + ord('a'))
          else:
               result += char
     return result


def main():
     pass


if __name__ == "__main__":
     main()
