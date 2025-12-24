import pandas as pd

#엑셀 읽기
dict_english = pd.read_excel('data_dict.xlsx', sheet_name = '공통표준용어') #변환대상
dict_description = pd.read_excel('data_dict.xlsx', sheet_name = '공통표준단어') #사전


#단어영문약어-영문명 짝지은 딕셔너리 만들기
    #(zip(a,b) = 컬럼 1대1 대응으로 튜플리스트) -> dict() = 딕셔너리로)
eng_description_map = dict(zip(
    dict_description['공통표준단어영문약어명'],
    dict_description['공통표준단어 영문명']
    ))


#용어 쪼개기
def split_abbr(abbr : str):
    if not isinstance(abbr,str):
        return []
    return abbr.split('_')


#쪼갠 용어에 맞는 값찾아서 연결
def get_abbr_description(abbr):
    abbr_parts = split_abbr(abbr)
    description_parts = []

    for key in abbr_parts:
        value = eng_description_map.get(key,'')
        if value:
            description_parts.append(value)

    return ''.join(description_parts)
    

#실행
    #apply = 자바 stream(). apply가 자동으로 인자넘겨줘서 인자 안써도됨
dict_english['공통표준용어영문명'] = dict_english['공통표준용어영문약어명'].apply(get_abbr_description)
dict_english.to_excel('data_dict.xlsx', index=False, sheet_name = '공통표준용어')
print('end')