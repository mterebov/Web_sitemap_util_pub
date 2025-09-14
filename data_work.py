import file_work as work
import urllib.parse as url
import os


def err_sym_clean(word: str):
    err_sym = ['/', '\\', '(', ')', '*', ',', '.', ':', '"', '«', '»', ' - ', "'"]
    for i in range(len(err_sym)):
        if err_sym[i] in word:
            flag = False
            break
        else:
            flag = True
    return flag


def russian_input(word: str):
    flag = False
    a_rus = ord('а')
    for i in range(len(word)):
        if a_rus <= ord(word[i].lower()) <= a_rus + 33:
            flag = True
            break
    return flag


def english_input(word: str):
    flag = True
    a_rus = ord('а')
    for i in range(len(word)):
        if a_rus <= ord(word[i].lower()) <= a_rus + 33:
            flag = False
            break
    return flag


def len_clean(word: str):
    if len(word.split(' ')) > 5:
        return False
    else:
        return True


def url_coding(data: list):
    outdata = []
    for word in data:
        outdata.append(url.quote(word))
    print("")
    return outdata

def to_lower(data: list):
    outdata = []
    for word in data:
        outdata.append(word.lower())
    return outdata


def clean(data: list):
    outdata = []
    errs = 0
    for word in data:
        if err_sym_clean(word):
            if len_clean(word):
                if ' - ' in word:
                    outdata.append(word.replace(' - ', '-'))
                else:
                    outdata.append(word)
            else:
                errs += 1
        else:
            errs += 1
    print(f"Исправлено {errs} ошибочных строк")
    return outdata


def quote_sort(data: list):
    data.sort()
    return data


def all_inclusie(ENV_key: str, input_file_name: str, output_file_name: str):
    work.file_write(('out/' + output_file_name), (url_coding(quote_sort(clean(work.file_get('src/' + input_file_name))))), 2, os.getenv(ENV_key))


def all_inclusie_down_reg(ENV_key: str, input_file_name: str, output_file_name: str):
    work.file_write(('uploads/' + output_file_name), (url_coding(quote_sort(clean(work.file_get(input_file_name))))), 2, os.getenv(ENV_key))

