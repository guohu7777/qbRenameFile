import httpx
from urllib.parse import urlparse
import re
import json
import asyncio

PATTERN = r"\[Sakurato\]\s+(Sousou\s+no\s+Frieren\s+S2)\s+\[(\d+)\](.*)"  # 正则表达式

RENAME_PATTERN = r"\1E\2 \3"  # 重命名正则表达式

URL = "http://localhost:8080"

parsed_url = urlparse(URL)
host_header = (
    f"{parsed_url.hostname}:{parsed_url.port}"
    if parsed_url.port
    else parsed_url.hostname
)

BASE_HEADERS = {
    "Host": host_header,
    "Referer": URL,
    "Origin": URL,
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0",
}

client = httpx.Client(base_url=URL, headers=BASE_HEADERS)


def login():
    name = ""
    password = ""

    uri = "/api/v2/auth/login"
    data = {"username": name, "password": password}
    response = client.post(uri, data=data)
    return response


def torrentList():
    uri = "/api/v2/torrents/info?category"
    response = client.get(uri).json()

    with open("out.json", "w", encoding="utf-8") as f:
        f.write(json.dumps(response, ensure_ascii=False, indent=2))
    return response


async def renameFileAsync(hash_val, newPath, oldPath, cookies):
    uri = "/api/v2/torrents/renameFile"
    data = {"hash": hash_val, "newPath": newPath, "oldPath": oldPath}
    async with httpx.AsyncClient(
        base_url=URL, headers=BASE_HEADERS, cookies=cookies
    ) as async_client:
        response = await async_client.post(uri, data=data)
        return response.text


async def reName(torrents):
    filtered = list(
        filter(
            lambda x: (
                re.search(PATTERN, x["content_path"].split("/")[-1])
                and x["root_path"] == ""
            ),
            torrents,
        )
    )

    # print(filtered[0]["content_path"].split("/")[-1])
    reNameList = []
    # return
    for torrent in filtered:
        text = torrent["name"]
        newName = re.sub(PATTERN, RENAME_PATTERN, text)
        # print(newName)

        oldPath = torrent["name"]

        reNameList.append(
            {"hash": torrent["hash"], "newPath": newName, "oldPath": oldPath}
        )

    cookies = client.cookies
    tasks = [
        renameFileAsync(item["hash"], item["newPath"], item["oldPath"], cookies)
        for item in reNameList
    ]
    results = await asyncio.gather(*tasks)

    for i, result in enumerate(results):
        print(
            f"重命名 {reNameList[i]['oldPath']} -> {reNameList[i]['newPath']}: {result}"
        )


def main():
    print("Hello from qbrenamefile!")
    login()
    torrents = torrentList()
    asyncio.run(reName(torrents))


if __name__ == "__main__":
    main()
