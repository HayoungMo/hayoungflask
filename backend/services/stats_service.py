#통계 서비스 ->DB에서 가져온 record를 받아 차트 만들기
#컨트롤러에서 통계계산을 직접하지 않아도 됨. 그것을 위해 분리함.
class BMIStatsService:
    """BMI 기록 통계 계산 서비스"""
    
    def __init__(self, records):
        self.records = records
    
    def get_summary(self):
        if not self.records:
            return {
                "count": 0,
                "average_bmi": 0,
                "max_bmi" : 0,
                "min_bmi": 0,
            }

        bmi_values = [float(record["bmi"])for record in self.records]
    
        return {
            "count": len(bmi_values),
            "average_bmi": round(sum(bmi_values) / len(bmi_values), 2),
            "max_bmi": round(max(bmi_values),2),
            "min_bmi": round(min(bmi_values),2),
        }

    def get_chart_data(self):
        labels = [
            record["created_at"].strftime("%m-%d %H:%M")
            for record in self.records
        ]
        
        bmi_values = [
            float(record["bmi"])
            for record in self.records
        ]
        
        return {
            "labels": labels,
            "bmi_values": bmi_values,
        }
    
    #키 구간별 평균 BMI
    def get_height_group_average_bmi(self):
        groups = {
            "150cm 미만": [],
            "150~160cm": [],
            "160~170cm": [],
            "170~180cm": [],
            "180cm 이상": [],
        }
        for record in self.records:
            height = float(record["height"])
            bmi = float(record["bmi"])

            if height < 150:
                groups["150cm 미만"].append(bmi)
            elif height < 160:
                groups["150~160cm"].append(bmi)
            elif height < 170:
                groups["160~170cm"].append(bmi)
            elif height < 180:
                groups["170~180cm"].append(bmi)
            else:
                groups["180cm 이상"].append(bmi)

        labels = []
        values = []

        for group_name, bmi_list in groups.items():
            labels.append(group_name)

            if bmi_list:
                average = round(sum(bmi_list) / len(bmi_list), 2)
            else:
                average = 0

            values.append(average)

        return {
            "labels": labels,
            "values": values,
        }
    #2.BMI 판정 비율 차트
    def get_category_count_data(self):
        counts = {
            "저체중": 0,
            "정상": 0,
            "과체중": 0,
            "비만": 0,
            "고도비만": 0,
        }
        
        for record in self.records:
            category = record["category"]
            
            if category in counts:
                counts[category] += 1
                
        return {
            "labels": list(counts.keys()),
            "values": list(counts.values()),
        }
