from bank import get as _get
def get(chapter="",keyword="",n=20,hindi=True):
    return _get("reasoning",chapter,keyword,n,hindi)
