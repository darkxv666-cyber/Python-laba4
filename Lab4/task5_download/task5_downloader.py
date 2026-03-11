import threading
import requests
import time
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt

times = []
sizes = []

def download(url, progress, label):

    start = time.time()

    try:
        r = requests.get(url, stream=True)
        total = int(r.headers.get('content-length', 0))

        filename = url.split("/")[-1]

        downloaded = 0

        with open(filename, "wb") as f:
            for chunk in r.iter_content(4096):

                if not chunk:
                    break

                f.write(chunk)
                downloaded += len(chunk)

                percent = int(downloaded / total * 100) if total else 0

                progress["value"] = percent
                label["text"] = f"{percent}%"

                root.update()

        end = time.time()

        times.append(end-start)
        sizes.append(downloaded)

    except Exception as e:
        label["text"] = "Error"


def start_download():

    urls = [url1.get(), url2.get(), url3.get()]

    threads = []

    bars = [bar1, bar2, bar3]
    labels = [label1, label2, label3]

    for i,url in enumerate(urls):

        if url.strip() != "":
            t = threading.Thread(
                target=download,
                args=(url,bars[i],labels[i])
            )

            threads.append(t)
            t.start()

    for t in threads:
        t.join()

    show_chart()


def show_chart():

    labels = ["File1","File2","File3"]

    plt.bar(labels[:len(times)], times)

    plt.ylabel("Download time (s)")
    plt.title("Download Times")

    plt.show()


# ---------- GUI ----------

root = tk.Tk()
root.title("File Downloader")

url1 = tk.StringVar()
url2 = tk.StringVar()
url3 = tk.StringVar()

tk.Label(root,text="URL 1").pack()
tk.Entry(root,textvariable=url1,width=60).pack()

bar1 = ttk.Progressbar(root,length=400)
bar1.pack()

label1 = tk.Label(root,text="0%")
label1.pack()


tk.Label(root,text="URL 2").pack()
tk.Entry(root,textvariable=url2,width=60).pack()

bar2 = ttk.Progressbar(root,length=400)
bar2.pack()

label2 = tk.Label(root,text="0%")
label2.pack()


tk.Label(root,text="URL 3").pack()
tk.Entry(root,textvariable=url3,width=60).pack()

bar3 = ttk.Progressbar(root,length=400)
bar3.pack()

label3 = tk.Label(root,text="0%")
label3.pack()


tk.Button(root,text="Start downloading!",command=start_download).pack(pady=20)

root.mainloop()