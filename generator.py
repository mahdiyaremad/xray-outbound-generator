import json
import random


output = []


with open("ip.txt", "r") as file:
    ip_list = file.read().splitlines()


with open("sni.txt", "r") as file:
    sni_list = file.read().splitlines()


with open("sample.json.mako", "r", encoding="utf-8") as file:
    outbound = file.read()


def generate(text: str, **kwargs) -> dict:
    for key in kwargs:
        text = text.replace(f"[{key}]", str(kwargs.get(key, f"[{key}]")))
    
    return json.loads(text)


def generator(targets: list[str], path: str, hash_id: str, *, start: int = 1, mode: str = "direct"):
    text = outbound.replace(" ([address])", "")
    for index, target in enumerate(targets, start=start):
        if mode == "direct":
            for ip in ip_list:
                for sni in sni_list:
                    yield generate(
                        outbound, 
                        address=ip,
                        index=index,
                        sni_domain=sni,
                        target_path=path,
                        target_domain=target,
                        hash_id=hash_id
                    )
        elif mode == "smart":
            for sni in sni_list:
                yield generate(
                    text, 
                    address=sni,
                    index=index,
                    sni_domain=sni,
                    target_path=path,
                    target_domain=target,
                    hash_id=hash_id
                )


def main():
    targets = [x.strip() for x in input("Domains (Seperated by ,): ").split(",")]
    path = input("Target Path: ").strip()
    hash_id = input("Target Hash: ").strip()

    for out in generator(targets, path, hash_id, mode="smart" if input("Do you have shecan? (y/n): ").lower() == "y" else "direct"):
        output.append(out)

    random.shuffle(output)

    with open("output.json", "w", encoding="utf-8") as file:
        json.dump(output, file, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()