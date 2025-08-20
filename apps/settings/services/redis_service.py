import json
import redis

redis_client = redis.StrictRedis(host="127.0.0.1", port=6379, db=0, decode_responses=True)

class AuthorRedisService:
    KEY = "authors"

    @classmethod
    def add_author(cls, author_id, name):
        author_data = {"id": author_id, "name": name}
        redis_client.hset(cls.KEY, author_id, json.dumps(author_data))

    @classmethod
    def get_author(cls, author_id):
        data = redis_client.hget(cls.KEY, author_id)
        if data:
            return json.loads(data)
        return None

    @classmethod
    def get_all_authors(cls):
        authors = redis_client.hgetall(cls.KEY)
        return [json.loads(v) for v in authors.values()]

    @classmethod
    def delete_author(cls, author_id):
        redis_client.hdel(cls.KEY, author_id)
