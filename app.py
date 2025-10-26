from flask import Flask
from redis import Redis

app = Flask(__name__)
# Connect to 'redis'—the service name defined in docker-compose.yml
redis = Redis(host='redis', port=6379)

@app.route('/')
def hello():
    # Increment the counter in Redis
    count = redis.incr('hits')
    
    return f"Hello World! I have been seen {count} times.\n"

if __name__ == "__main__":
    # The container will run the app on port 5000
    app.run(host="0.0.0.0", port=5000)
