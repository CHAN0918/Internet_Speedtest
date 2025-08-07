import speedtest as st

def speed_test():
    test = st.Speedtest()

    downspeed = test.download()
    downspeed = round(downspeed / (10**6), 2)
    print("Download Speed in Mbps: ", downspeed)

    upspeed = test.upload()
    upspeed = round(upspeed / (10**6), 2)
    print("Upload Speed in Mbps: ", upspeed)

    ping = test.results.ping
    print("Internet Ping: ", ping)


speed_test()