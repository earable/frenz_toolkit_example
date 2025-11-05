# Get data directly from the band, without processing
from frenztoolkit import Streamer
import time

# Initialize the streamer with your device ID and product key
streamer = Streamer(
    device_id="FRENZXX",
    product_key="YYY",
    data_folder="./recorded_data",
    turn_off_light=True,
)

# Start the streaming session
streamer.start()

# Save previous shape to compare
previous_shape_eeg = None
previous_shape_imu = None
previous_shape_ppg = None
previous_shape_hr = None
previous_shape_spo2 = None

try:
    while True:
        if streamer.session_dur > 8*60*60:
            break

        raw_data = streamer.get_raw_data_realtime()
        #Format: raw_data["eeg"] is a numpy array directly [N, 7] = [timestamp, ch1, ch2, ch3, ch4, ch5, ch6]
        raw_eeg = raw_data["eeg"]  # Shape: [N, 7]
        raw_imu = raw_data["imu"]  # Shape: [N, 4]
        raw_ppg = raw_data["ppg"]  # Shape: [N, 4]
        raw_hr = raw_data["hr"]     # Shape: [N, 2]
        raw_spo2 = raw_data["spo2"] # Shape: [N, 2]

        if previous_shape_eeg is not None:
            if raw_eeg.shape != previous_shape_eeg:
                # print(f"EEG shape changed: {raw_eeg.shape} -> {previous_shape_eeg}")
                # new data received
                print("eeg_shape: ", raw_eeg.shape)
                print("raw_eeg: ", raw_eeg)
        previous_shape_eeg = raw_eeg.shape

        if previous_shape_imu is not None:
            if raw_imu.shape != previous_shape_imu:
                # print(f"IMU shape changed: {raw_imu.shape} -> {previous_shape_imu}")
                print("imu_shape: ", raw_imu.shape)
                print("raw_imu: ", raw_imu)
        previous_shape_imu = raw_imu.shape

        if previous_shape_ppg is not None:
            if raw_ppg.shape != previous_shape_ppg:
                # print(f"PPG shape changed: {raw_ppg.shape} -> {previous_shape_ppg}")
                print("ppg_shape: ", raw_ppg.shape)
                print("raw_ppg: ", raw_ppg)
        previous_shape_ppg = raw_ppg.shape

        if previous_shape_hr is not None:
            if raw_hr.shape != previous_shape_hr:
                # print(f"HR shape changed: {raw_hr.shape} -> {previous_shape_hr}")
                print("hr_shape: ", raw_hr.shape)
                print("raw_hr: ", raw_hr)
        previous_shape_hr = raw_hr.shape

        if previous_shape_spo2 is not None:
            if raw_spo2.shape != previous_shape_spo2:
                # print(f"SPO2 shape changed: {raw_spo2.shape} -> {previous_shape_spo2}")
                print("spo2_shape: ", raw_spo2.shape)
                print("raw_spo2: ", raw_spo2)
        previous_shape_spo2 = raw_spo2.shape

        time.sleep(0.01)
except KeyboardInterrupt:
    print("Keyboard interrupt")
    streamer.stop()
except Exception as e:
    print(f"Error: {e}")
    streamer.stop()
# Stop the session and save data to disk
streamer.stop()