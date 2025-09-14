def file_get(path: str):
    outdata = []
    with open(path, 'r', encoding="utf8") as f:
        data = f.readlines()
    for word in data:
        outdata.append(word.replace('\n', ''))
    return outdata


def file_write(path: str, data: list, method: int, link: str):
    outdata = []
    match method:
        case 0:
            outdata = data
        case 1:
            for word in data:
                outdata.append(word + '\n')
        case 2:
            for word in data:
                outdata.append(link + word + '\n')
        case _:
            print("Неизвесный метод записи файла")
            return 0
    with open(path, 'w', encoding="utf8") as f:
        for word in outdata:
            f.write(word)
    print(f"Запись файла {path} завершена")
    return 0
