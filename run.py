import uvicorn


if __name__=='__main__':
    uvicorn.run(
        'src.main:app',
        host='locahost',
        port=5000,
        reload=True
    )