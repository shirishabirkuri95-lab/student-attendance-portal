import asyncio, aiohttp, time

async def download_one(session, url, i):
    async with session.get(url) as res:
        data = await res.text()
        print(f"{i} Done - {len(data)} chars")
        return len(data)

async def main():
    start = time.time()
    urls = ["https://example.com"] * 5  # 55,000 records laaga test ki 5
    async with aiohttp.ClientSession() as session:
        tasks = [download_one(session, u, i) for i, u in enumerate(urls)]
        await asyncio.gather(*tasks)
    print(f"Total Time: {time.time() - start:.2f} sec - Non-blocking!")

if __name__ == "__main__":
    asyncio.run(main())
