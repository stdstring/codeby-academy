source = '++++++....._____+++++.___._..___++++++....._._._++++++......_.__++++++...._._.._+++++.__._....__++++++.__.___.._++++++._.._.__._++++++......_.__+++++.____..._._+++++.____..._._+++++.___._..___++++++.._.._.___++++++....__..__+++++.___..___._+++++.__.___._._+++++++...._..__++++++._________++++++._________++++++.___._.___'

def decode_block(block: str) -> str:
    # ., _, + -> 3, 5, 2
    dest = block.replace('.', '3').replace('_', '5').replace('+', '2')
    # 3->1, 5->0, 2->2
    dest = dest.replace('3', '1').replace('5', '0')
    # remove lead 2
    dest = dest.lstrip('2')
    if not dest:
        return None
    number = int(dest, 2)
    ch = (number - 2) // 10
    return chr(ch)

def main():
    blocks = [source[i:i+16] for i in range(0, len(source), 16)]
    result = ''
    for block in blocks:
        ch = decode_block(block)
        print(f"{block!r:22} -> {ch!r}")
        if ch:
            result += ch
    print("\nDECODED:", repr(result))

if __name__ == "__main__":
    main()