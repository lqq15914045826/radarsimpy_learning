import radarsimpy as rsp
import numpy as np

# 1 雷达参数
radar = rsp.Radar(
    transmitter = {
        "location": (0,0,0),
        "power": 10,
        "carrier_frequency": 77e9,
        "bandwidth": 1e9,
        "pulse_length": 50e-6
    },

    receiver = {
        "location": (0,0,0),
        "gain": 20,
        "noise_figure": 4
    }
)

# 2 场景目标
target = rsp.Target(
    location=(5,0,0),   # 5米
    rcs=10
)

# 3 运行仿真
result = rsp.simulate(radar, [target])

# 4 获取ADC信号
adc_data = result["baseband"]

print(adc_data.shape)