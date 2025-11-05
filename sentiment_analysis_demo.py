from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline

from utils import ModelPath

model_name = "nlptown/bert-base-multilingual-uncased-sentiment"
# 加载分词器和模型
tokenizer = AutoTokenizer.from_pretrained(ModelPath.resolve(model_name))
model_name = AutoModelForSequenceClassification.from_pretrained(ModelPath.resolve(model_name))

# 创建情感分析器
classifier = pipeline('sentiment-analysis', model=model_name, tokenizer=tokenizer)

# 进行情感分析
result = classifier("I love this product!")
print(result)

result = classifier("你是谁？")
print(result)