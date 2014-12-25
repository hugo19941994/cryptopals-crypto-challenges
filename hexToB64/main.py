__author__ = 'Hugo'
import base64
import binascii


def convert_to_base64(var):
    num = binascii.a2b_hex(var)
    encoded2 = base64.b64encode(num)
    return encoded2


def xor(var1, var2):
    return '{:x}'.format(int(var1, 16) ^ int(var2, 16))


print('Set 1 - Exercise 1')
h = '49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d'
print(convert_to_base64(h))
print('----\n')

print('Set 1 - Exercise 2')
a = '1c0111001f010100061a024b53535009181c'
b = '686974207468652062756c6c277320657965'
result = int(a, 16) ^ int(b, 16)  # convert to integers and xor them together
print('{:x}'.format(result))  # encode as hex and print
print('----\n')

print('Set 1 - Exercise 3')
c = '1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736'
keywords = ['the', 'be', 'to', 'of', 'and', 'in', 'that', 'have',
            ' I ', 'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you',
            'do', 'at', 'this', 'but', 'his', 'by', 'from', 'they',
            'we', 'say', 'her', 'she', 'or', 'an', 'will', 'my',
            'one', 'all', 'would', 'there', 'their', 'what', 'so',
            'up', 'out', 'if', 'about', 'who', 'get', 'which', 'go',
            'me', 'when', 'make', 'can', 'like', 'time', 'no', 'just',
            'him', 'know', 'take', 'people', 'into', 'year', 'your',
            'good', 'some', 'could', 'them', 'see', 'other', 'than',
            'then', 'now', 'look', 'only', 'come', 'its', 'over', 'think',
            'also', 'back', 'after', 'use', 'two', 'how', 'our', 'work',
            'first', 'well', 'way', 'even', 'new', 'want', 'because', 'any',
            'these', 'give', 'day', 'most', 'us']  # add 'a',
for x in range(0, 256):
    string = str(hex(x)[2:]) * 34
    if len(string) < 68:
        string2 = ''
        for i in range(0, len(string)):
            string2 += '0' + string[i]
        string = string2
    # print('Key    ' + string)
    result = int(c, 16) ^ int(string, 16)  # convert to integers and xor them together
    # print('Result {:068x}'.format(result))        # encode as hex and print
    result3 = '{:068x}'.format(result)
    decode = binascii.unhexlify(result3)
    decoded = str(decode)
    decoded = decoded[2:-1]
    # print(decoded)
    if any((word + " " or " " + word) in decoded for word in keywords):
        print('Decode ' + decoded)
        # print(bytes.fromhex(result3))
        print()
print('----\n')


def xor_one_byte(var):
    for x in range(0, 256):
        string = str(hex(x)[2:]) * 34
        if len(string) < 60:
            string2 = ''
            for i in range(0, len(string)):
                string2 += '0' + string[i]
            string = string2
        # print('Key    ' + string)
        result = int(var, 16) ^ int(string, 16)  # convert to integers and xor them together
        # print('Result {:068x}'.format(result))        # encode as hex and print
        result3 = '{:068x}'.format(result)
        decode = binascii.unhexlify(result3)
        decoded = str(decode)
        decoded = decoded[2:-1]
        # print(decoded)
        if any((word + " " or " " + word) in decoded for word in keywords):
            print('Decode ' + decoded)
            # print(bytes.fromhex(result3))
            print()


print('Set 1 - Exercise 4')
f = open('D:/Users/Hugo/Desktop/4.txt', 'r')
for each in f:
    # print(each)
    xor_one_byte(each)

print('----\n')