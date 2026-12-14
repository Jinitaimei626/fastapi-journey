from fastapi import APIRouter
import asyncio
import time

router = APIRouter(prefix='/test',tags=['并发测试'])

async def mock_io_task(task_id:int):
    await asyncio.sleep(2)
    return task_id

@router.get('/concurrent')
async def test_concurrent():
    start_t = time.time()

    #并发版 耗时2s
    tasks = [mock_io_task(1),mock_io_task(2),mock_io_task(3)]
    result = await asyncio.gather(*tasks)

    #串行版 耗时6s
    # result = []
    # for i in [1,2,3]: 
    #     result.append(await mock_io_task(i))



    end_t = time.time()
    cost = round(end_t - start_t, 2)

    return {
        "message":"并发执行完成",
        "状态码":result,
        "耗时——秒":cost
    }