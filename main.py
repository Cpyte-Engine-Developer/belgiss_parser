import json

import requests


def main():
    with open("sertificates.json", "w") as f:
        items = []
        session = requests.Session()

        for i in range(1, 591484, 500):
            headers = {
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:131.0) Gecko/20100101 Firefox/131.0',
                'Accept': 'application/json, text/javascript, */*; q=0.01',
                'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
                # 'Accept-Encoding': 'gzip, deflate, br, zstd',
                'X-Requested-With': 'XMLHttpRequest',
                'Origin': 'https://tsouz.belgiss.by',
                'Connection': 'keep-alive',
                'Referer': 'https://tsouz.belgiss.by/',
                'Sec-Fetch-Dest': 'empty',
                'Sec-Fetch-Mode': 'cors',
                'Sec-Fetch-Site': 'same-site',
                'Priority': 'u=0',
            }
            params = {
                "page": i,
                "per-page": 500,
                "sort": "-certdecltr_id",
                "query[trts]": "1",
            }
            try:
                response = session.get(
                    "https://api.belgiss.by/tsouz/tsouz-certifs-light", 
                    params=params,
                    headers=headers,
                    verify=False
                ).json()

                for item in response["items"]:
                    headers = {
                        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:131.0) Gecko/20100101 Firefox/131.0',
                        'Accept': 'application/json, text/javascript, */*; q=0.01',
                        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
                        # 'Accept-Encoding': 'gzip, deflate, br, zstd',
                        'X-Requested-With': 'XMLHttpRequest',
                        'Origin': 'https://tsouz.belgiss.by',
                        'Connection': 'keep-alive',
                        'Referer': 'https://tsouz.belgiss.by/',
                        'Sec-Fetch-Dest': 'empty',
                        'Sec-Fetch-Mode': 'cors',
                        'Sec-Fetch-Site': 'same-site',
                    }
                    item_response = session.get(
                        f"https://api.belgiss.by/tsouz/tsouz-certifs/{int(item['documents_id'])}",
                        headers=headers,
                        verify=False
                    ).json()

                    items.append({
                        "Регистрационный номер": f"{item['DocId']} https://tsouz.belgiss.by/#!/tsouz/certifs/{item['documents_id']}/view",
                        "Ссылка регистрационного номера": f"https://tsouz.belgiss.by/#!/tsouz/certifs/{item['documents_id']}/view",
                        "Начальная дата действия статуса": item["certdecltr_DocStatusDetails"]["StartDate"],
                        "Конечная дата действия статуса": item["certdecltr_DocStatusDetails"]["EndDate"],
                        "Статус действия": item["certdecltr_DocStatusDetails"]["DocStatusCode"],
                        "Наименование заявителя": item["certdecltr_Applicant"],
                        "Наименование изготовителя": item["certdecltr_Manufacturer"],
                        "Наименование объекта оценки соответствия": item["certdecltr_ProductName"],
                        "Вид документа об оценке соответствия": item_response["certdecltr_ConformityDocDetails"]["ConformityDocKindCode"],
                        "Схема сертификации (декларирования)": item_response["certdecltr_ConformityDocDetails"]["CertificationSchemeCode"],
                        "Номер технического регламента": item_response["certdecltr_ConformityDocDetails"]["TechnicalRegulationId"],
                        "Полное наименование органа по сертификации (из аттестата аккредитации)": item_response["certdecltr_ConformityDocDetails"]["ConformityAuthorityV2Details"]["BusinessEntityName"],
                        "Наименование организации, выдавшей документ": item_response["certdecltr_ConformityDocDetails"]["ComplianceDocDetails"][0]["BusinessEntityName"],
                    })
            except Exception as e:
                print(e)

            json.dump(items, f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    main()
