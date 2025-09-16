from dataclasses import dataclass
from pydantic import BaseModel, Field, field_validator
import re


@dataclass
class KafkaTopic:
    name: str
    partitions: int
    replication: int

    def post_init(self):

        if self.partitions < 1:
            raise ValueError("partitions должен быть >= 1")
        if self.replication < 1:
            raise ValueError("replication должен быть >= 1")
        if not re.match(r'^[a-z0-9_-]+$', self.name):
            raise ValueError("имя должно содержать только строчные буквы, цифры, символы подчеркивания или дефисы")



class KafkaTopicPydantic(BaseModel):
    name: str
    partitions: int = Field(ge=1)
    replication: int = Field(ge=1)

    @field_validator('name')
    @classmethod
    def validate_name(cls, v):

        if not re.match(r'^[a-z0-9_-]+$', v):
            raise ValueError('Название топика должно содержать только строчные буквы, цифры, символы подчеркивания или дефисы')
        return v



if __name__ == "__main__":

    print("=== Dataclass Example ===")
    try:
        topic1 = KafkaTopic(name="orders", partitions=3, replication=2)
        print(topic1)
        # topic_invalid = KafkaTopic(name="Invalid Name", partitions=0, replication=0) # Вызовет ошибку
    except ValueError as e:
        print(f"Validation Error: {e}")


    print("\n=== Pydantic Example ===")
    try:
        topic2 = KafkaTopicPydantic(name="user-events", partitions=2, replication=1)
        print(topic2)
        print(f"Model dump: {topic2.model_dump()}")
        topic_invalid_pydantic = KafkaTopicPydantic(name="Invalid Topic", partitions=0, replication=-1)
    except Exception as e:
        print(f"Pydantic Validation Error: {e}")