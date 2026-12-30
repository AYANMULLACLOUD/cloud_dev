DISK_USAGE=$(df / | tail -1 | awk '{print $5}' | sed 's/%//')

if [ "$DISK_USAGE" -gt 80 ]; then
    echo "WARNING: Disk usage is high ($DISK_USAGE%)!"
else
    echo "OK: Disk usage is healthy ($DISK_USAGE%)."
fi

