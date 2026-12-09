import sys

import requests


def brute(url, wordlist):
    for word in wordlist:
        try:
            url_final = '{}/{}'.format(url, word.strip())
            resposta = requests.get(url_final)
            code = resposta.status_code
            if code != 404:
                print("{} -- {}".format(url_final, code))
        except KeyboardInterrupt:
            sys.exit(0)
        except Exception as error:
            print(error)
            pass


if __name__ == "__main__":
    try:
        print("=========DIRBRUTE=========")
        url = sys.argv[1]
        wordlt = sys.argv[2]
        with open(wordlt, 'r') as arquivo:
            wordlt = arquivo.readlines()
            brute(url, wordlt)
        print('==========================')
    except:
        print('Usage: python3 dirbrute.py http://example.com wordlist_example.txt | OR PATH/TO/WORDLIST')