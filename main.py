import os

import pandas as pd

# EPG 源
x_tvg_url = "http://epg.51zmt.top:8000/e1.xml.gz"


def txt2df(txt_path):
    return pd.read_csv(txt_path, header=None)


def df_to_m3u(
    df,
    m3u_path,
    tv_logo_url,
    tv_show_url,
):
    df.iloc[:, 2] = df.iloc[:, 2].str.replace(":/", "")
    # 数据示例：CCTV1综合,rtp://235.254.198.1:1280,CCTV1
    with open(m3u_path, "w", encoding="utf-8") as f:
        f.write(f'#EXTM3U x-tvg-url="{x_tvg_url}"\n')
        for line in df.iloc:
            # 如果没匹配上节目单，不添加 ID 和图标地址
            if pd.isna(line[3]):
                f.write(
                    f'#EXTINF:-1,tvg-id="" tvg-name="{line[1]}" tvg-logo="" group-title="IPTV",{line[1]}\n'
                )
            else:
                f.write(
                    f'#EXTINF:-1,tvg-id="{line[3]}" tvg-name="{line[1]}" tvg-logo="{tv_logo_url}{line[3]}.png" group-title="IPTV",{line[1]}\n'
                )
            f.write(f"{tv_show_url}{line[2]}\n")


def main():
    from config import config

    # 局域网内的 logo 地址和单播地址
    tv_logo, tv_show_url = config()

    # 输出局域网和公网的地址
    for src, out, logo, show_url in [
        ("提取组播结果-高清.csv", "tv.m3u", tv_logo, tv_show_url),
        ("提取组播结果-低清.csv", "tv-480i.m3u", tv_logo, tv_show_url),
    ]:
        df_to_m3u(
            txt2df(os.path.join("提取组播结果", src)),
            os.path.join("m3u", out),
            logo,
            show_url,
        )


if __name__ == "__main__":
    main()
