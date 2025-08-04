def create_report(data_file_name: str, report_file_name: str) -> None:
    with open(data_file_name, "r") as f:
        data = {}
        for i in [line.strip("\n").split(",") for line in f]:
            if data.get(i[0]):
                data[i[0]] += int(i[1])
            else:
                data[i[0]] = int(i[1])
        data["result"] = data["supply"] - data["buy"]
        with open(report_file_name, "w") as fn:
            fn.write(f"supply,{data['supply']}\n")
            fn.write(f"buy,{data['buy']}\n")
            fn.write(f"result,{data['result']}\n")
