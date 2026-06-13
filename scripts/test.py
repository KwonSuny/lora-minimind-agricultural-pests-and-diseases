from transformers import AutoTokenizer
# 加载训练好的 MiniMind Tokenizer
tokenizer = AutoTokenizer.from_pretrained(r"C:/学习资料/人工智能原理/实验/待处理/戎永涛_邝莘尧_黄恒炼/minimind-master/model/")
# 示例句子
sentence = ["hello world", "你好，世界","人工智能大作业"]
for s in sentence:
    encoded = tokenizer.encode(s)
    print("编码结果:", encoded)
    decoded = tokenizer.decode(encoded)
    print("解码结果:", decoded)
