def decode_password(seed: str, start: int, length: int):
    extended_password = seed
    n = 0
    while len(extended_password) < start + length:
        extended_password += extended_password[n : n + n + 1][::-1]
        n += 1
        # print(extended_password)
    return extended_password[start - 1 : start + length - 1]


if __name__ == "__main__":
    print(decode_password(seed="fgncvprw", start=1529, length=16))


def test_decode_password():
    assert decode_password(seed="abcde", start=60, length=8) == "dceacbed"
