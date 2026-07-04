"""
GTSRB 43 类 → 德国交通标志编号 (Zeichen) 映射表。

每个条目对应 Wikimedia Commons 上的 SVG 文件名前缀。
标准 URL 格式: https://commons.wikimedia.org/wiki/File:Zeichen_<nummer>.svg
或 https://upload.wikimedia.org/wikipedia/commons/thumb/... 
"""

# key: GTSRB class_id (0-42)
# value: (zeichen_nummer, description_de)
# zeichen_nummer 对应 Wikimedia 上的 File:Zeichen_<nummer>.svg
GALLERY_MAP = {
    0:  ("274-20", "Speed limit (20km/h)"),
    1:  ("274-30", "Speed limit (30km/h)"),
    2:  ("274-50", "Speed limit (50km/h)"),
    3:  ("274-60", "Speed limit (60km/h)"),
    4:  ("274-70", "Speed limit (70km/h)"),
    5:  ("274-80", "Speed limit (80km/h)"),
    6:  ("278-80", "End of speed limit (80km/h)"),
    7:  ("274-100", "Speed limit (100km/h)"),
    8:  ("274-120", "Speed limit (120km/h)"),
    9:  ("276",    "No passing"),
    10: ("277",    "No passing for vehicles over 3.5 metric tons"),
    11: ("301",    "Right-of-way at the next intersection"),
    12: ("306",    "Priority road"),
    13: ("205",    "Yield"),
    14: ("206",    "Stop"),
    15: ("250",    "No vehicles"),
    16: ("253",    "Vehicles over 3.5 metric tons prohibited"),
    17: ("267",    "No entry"),
    18: ("101",    "General caution"),
    19: ("103-10", "Dangerous curve to the left"),
    20: ("103-20", "Dangerous curve to the right"),
    21: ("105-10", "Double curve"),
    22: ("112",    "Bumpy road"),
    23: ("114",    "Slippery road"),
    24: ("121-10", "Road narrows on the right"),
    25: ("123",    "Road work"),
    26: ("131",    "Traffic signals"),
    27: ("133-10", "Pedestrians"),
    28: ("136-10", "Children crossing"),
    29: ("138-10", "Bicycles crossing"),
    30: ("101-51", "Beware of ice/snow"),
    31: ("142-10", "Wild animals crossing"),
    32: ("282",    "End of all speed and passing limits"),
    33: ("209-20", "Turn right ahead"),
    34: ("209-10", "Turn left ahead"),
    35: ("209-30", "Ahead only"),
    36: ("214-20", "Go straight or right"),
    37: ("214-10", "Go straight or left"),
    38: ("222-10", "Keep right"),
    39: ("222-20", "Keep left"),
    40: ("215",    "Roundabout mandatory"),
    41: ("280",    "End of no passing"),
    42: ("281",    "End of no passing by vehicles over 3.5 metric tons"),
}
