URI="http://apis.data.go.kr/B552584/ArpltnInforInqireSvc/getMinuDustFrcstDspth?serviceKey="
SERVICE_KEY="BbMniPvzAIubJkZEShic6i3YCqhLvd5SF%2Bs1gyMpYQ9mMoaB1fvOm8rTC2DzNggSg%2F72M90CinY%2B040yhG34%2FQ%3D%3D"

returnType="&returnType=xml"
searchDate="&searchDate=2026-02-07"
informCode="&informCode=PM10"

URI=URI+SERVICE_KEY+returnType+searchDate+informCode

print(URI)

import requests
response=requests.get(URI)
print(response.text)

from bs4 import BeautifulSoup
import pandas

soup = BeautifulSoup(response.content, features="xml")
all_items = soup.find_all('item')

latest_time = all_items[0].find('dataTime').text
print(f"기준 발표 시각: {latest_time}")

target_region = input("조회할 지역을 입력하세요: ")

for item in all_items[:3]:
    current_time = item.find('dataTime').text
    
    if current_time == latest_time:
        target_date = item.find('informData').text
        summary = item.find('informOverall').text
        grade_text = item.find('informGrade').text
        
        grade_list = grade_text.split(',')
        
        print(f"날짜: {target_date}")
        print(f"예보: {summary}")
        
        found = False
        
        for region_info in grade_list:
            if target_region in region_info:
                status = region_info.split(':')[-1].strip()
                print(f"{target_region}의 상태는 '{status}입니다.")
                found = True
                break
        if not found:
            print(f"'{target_region}' 지역 정보를 찾을 수 없습니다")
                
        print("-"*30)
        
    else:
        break
    
    
    