def time_diff(h1, m1, h2, m2):
    h_diff = int(h1) - int(h2)
    if h_diff < 0:
        h_diff += 24
    m_diff = int(m1) - int(m2)
    if m_diff < 0:
        m_diff += 60
    return h_diff, m_diff

def hour_and_minute(timestring):
    time = timestring.split('T')[1]
    sunrise_hour = time.split(':')[0]
    sunrise_minute = time.split(':')[1]
    return sunrise_hour, sunrise_minute
