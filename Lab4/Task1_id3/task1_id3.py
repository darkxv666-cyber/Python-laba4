import os
import struct
import argparse

# Структура ID3v1
TAG_STRUCT = struct.Struct("3s30s30s30s4s30sB")

def process_file(filepath, dump=False, genre_value=None):
    try:
        with open(filepath, "r+b") as f:
            f.seek(-128, os.SEEK_END)
            data = f.read(128)

            if len(data) != 128:
                return

            tag = TAG_STRUCT.unpack(data)

            if tag[0] != b'TAG':
                return

            title = tag[1].decode('latin1').rstrip('\x00')
            artist = tag[2].decode('latin1').rstrip('\x00')
            album = tag[3].decode('latin1').rstrip('\x00')
            year = tag[4].decode('latin1').rstrip('\x00')
            comment = tag[5]
            genre = tag[6]

            # Определение номера трека (ID3v1.1)
            track_number = 0
            if comment[-2] == 0:
                track_number = comment[-1]

            print(f"{artist} - {title} - {album}")

            if dump:
                print("HEX DUMP:")
                print(data.hex())
                print("-" * 50)

            # Автоматическая установка номера трека и жанра
            need_update = False

            if track_number == 0:
                comment = comment[:-2] + bytes([0, 1])
                need_update = True

            if genre == 255 and genre_value is not None:
                genre = genre_value
                need_update = True

            if need_update:
                f.seek(-128, os.SEEK_END)
                new_tag = TAG_STRUCT.pack(
                    b'TAG',
                    tag[1],
                    tag[2],
                    tag[3],
                    tag[4],
                    comment,
                    genre
                )
                f.write(new_tag)

    except Exception as e:
        print(f"Ошибка при обработке {filepath}: {e}")


def main():
    parser = argparse.ArgumentParser(description="ID3v1 Reader")
    parser.add_argument("directory", help="Папка с mp3 файлами")
    parser.add_argument("-d", action="store_true", help="Вывести hex-дамп")
    parser.add_argument("-g", type=int, help="Установить номер жанра (если не задан)")

    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        print("Указанная папка не существует")
        return

    for filename in os.listdir(args.directory):
        if filename.lower().endswith(".mp3"):
            filepath = os.path.join(args.directory, filename)
            process_file(filepath, dump=args.d, genre_value=args.g)


if __name__ == "__main__":
    main()