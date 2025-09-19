# Scapy DNS Playground

[![Python Version](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/downloads/)

Scapyを使ってDNS ANYクエリ（qtype=255）を自由に作成し、送信するためのシンプルな実験環境です。

## 概要

このプロジェクトは、ネットワークライブラリ`Scapy`を用いて、指定したDNSサーバーに対してDNS `ANY`クエリを送信するPythonスクリプトを提供します。`.env`ファイルを通じて、送信元IPアドレス、宛先DNSサーバー、問い合わせるドメイン名を簡単に設定できます。

DNSの動作学習や、ネットワークパケットの生成テストなどに役立ちます。

## 特徴

- ScapyによるDNSパケットの柔軟な作成
- DNS ANY (qtype=255) クエリの送信に特化
- `.env`ファイルによる簡単な設定管理

## 要件

- Python 3.13 以上
- [uv](https://github.com/astral-sh/uv) 

## インストール

1.  このリポジトリをクローンします。
    ```bash
    git clone https://github.com/your-username/scapy-dns-playground.git
    cd scapy-dns-playground
    ```

2.  `uv` を使って仮想環境を作成し、依存パッケージをインストールします。
    ```bash
    # 仮想環境を作成
    uv venv

    # 仮想環境を有効化 (macOS / Linux)
    source .venv/bin/activate
    # (Windowsの場合: .venv\Scripts\activate)

    # pyproject.toml の情報から依存関係をインストール
    uv pip install .
    ```

## 使い方

1.  設定ファイルの準備
    `.env.example`ファイルをコピーして、`.env`ファイルを作成します。
    ```bash
    cp .env.example .env
    ```

2.  環境変数の設定
    作成した`.env`ファイルをエディタで開き、各値をあなたの環境に合わせて編集します。
    ```.env
    # 送信元IPアドレス
    TARGET=192.168.1.10

    # 問い合わせ先のDNSサーバー
    DNS1=8.8.8.8

    # 問い合わせるドメイン名
    QNAME=example.com
    ```

3.  スクリプトの実行
    管理者権限でスクリプトを実行します。Rawパケットを送信するため、多くの場合`sudo`が必要です。
    ```bash
    sudo python send_dns_query.py 
    ```
    実行すると、`.env`で設定した内容に基づいてDNSクエリパケットが送信されます。

## 設定

`.env`ファイルで以下の変数を設定できます。

| 変数名  | 説明                               | デフォルト例       |
| :------ | :--------------------------------- | :----------------- |
| `TARGET`  | 送信元となるマシンのIPアドレス     | `127.0.0.1`        |
| `DNS1`    | 問い合わせ先のDNSサーバーのIPアドレス | `1.1.1.1`          |
| `QNAME`   | 名前解決をしたいドメイン名         | `www.google.com`   |

## ⚠️ 注意

- このスクリプトはRawソケットを使用するため、実行には管理者権限（`sudo`など）が必要な場合があります。
- パケット送信は、ご自身の管理下にあるネットワーク環境や、許可されたテスト環境でのみ実施してください。意図しないネットワークへの影響にご注意ください。
