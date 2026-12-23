# 班級：行銷四甲
# 姓名：黃語甄
# 學號：D1245411
# 作業：數位行銷程式設計基礎 Python 期末考 上機實作

ads = [
    {"campaign": " A_Search ", "impressions": 1000, "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000, "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0, "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500, "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000, "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000, "clicks": 0, "cost": 0, "orders": 0},
]
CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    if impressions == 0:
        ctr = None
    else:
        ctr = clicks / impressions

    if orders == 0:
        cpa = None
    else:
        cpa = cost / orders

    return (ctr, cpa)


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    if impressions == 0:
        return "尚無曝光"
    elif ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    elif ctr >= ctr_min:
        return "觀察轉換"
    else:
        return "換素材"


def run_test(test_name, current_ads, ctr_min, cpa_limit):
    print(f"=== {test_name}（CTR_MIN={ctr_min}, CPA_LIMIT={cpa_limit}）===")

    # 每組測試都重新初始化名單、分類計數與加總變數
    scale_list = []
    counts = {
        "尚無曝光": 0,
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0,
    }
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    for ad in current_ads:
        clean_name = ad["campaign"].strip().lower()
        impressions = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        advice = decide(impressions, ctr, cpa, ctr_min=ctr_min, cpa_limit=cpa_limit)

        counts[advice] += 1
        if advice == "加碼":
            scale_list.append(clean_name)

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders

        ctr_text = "NA" if ctr is None else f"{ctr:.2%}"
        cpa_text = "NA" if cpa is None else f"{cpa:.2f}"
        print(f"{clean_name}  CTR={ctr_text}  CPA={cpa_text}  建議={advice}")

    overall_ctr = None if total_impressions == 0 else total_clicks / total_impressions
    overall_cpa = None if total_orders == 0 else total_cost / total_orders

    overall_ctr_text = "NA" if overall_ctr is None else f"{overall_ctr:.2%}"
    overall_cpa_text = "NA" if overall_cpa is None else f"{overall_cpa:.2f}"

    print("--- 整體摘要 ---")
    print(f"廣告數：{len(current_ads)}")
    print(
        f"分類筆數：尚無曝光={counts['尚無曝光']}、"
        f"加碼={counts['加碼']}、"
        f"觀察轉換={counts['觀察轉換']}、"
        f"換素材={counts['換素材']}"
    )
    print(f"加碼名單：{scale_list}")
    print(
        f"四項總數：總曝光={total_impressions}、"
        f"總點擊={total_clicks}、"
        f"總花費={total_cost}、"
        f"總訂單={total_orders}"
    )
    print(f"整體 CTR={overall_ctr_text}  整體 CPA={overall_cpa_text}")
    print()


# 執行四組必要測試（不覆寫原始 ads）
run_test("測試一", ads, CTR_MIN, CPA_LIMIT)
run_test("測試二", ads, 0.04, CPA_LIMIT)
run_test("測試三", [ads[2]], CTR_MIN, CPA_LIMIT)
run_test("測試四", [], CTR_MIN, CPA_LIMIT)
