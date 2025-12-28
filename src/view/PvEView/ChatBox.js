import React, { useState, useRef, useEffect, useImperativeHandle } from 'react';
import { Input, Button, Space, Row, Col, List, Avatar, Spin } from 'antd';
import { SendOutlined } from '@ant-design/icons';
import axios from 'axios';
import { douzeroDemoUrl } from '../../utils/config';
import qs from 'query-string';

const ChatBox = React.forwardRef(({ userMessage }, ref) => {
    const [message, setMessage] = useState('');
    const [messages, setMessages] = useState([]); // 存储所有的消息，包括AI和用户消息
    const inputRef = useRef(null);
    const listRef = useRef(null); // 创建 List 的 ref
    // 每次 messages 改变时，滚动条自动跳到底部
    useEffect(() => {
        if (listRef.current) {
            const list = listRef.current;
            list.scrollTop = list.scrollHeight; // 滚动到底部
        }
    }, [messages]); // 依赖 messages 的变化
    // 暴露给父组件的函数
    useImperativeHandle(ref, () => ({
        sendMessage: (text) => {
            console.log(text);
            const formattedHistory = [{
                content: text,
                role: 'user',
            }];
            console.log(formattedHistory);
            fetchAiResponse(formattedHistory, 'noNeed');
        },  // 发送消息函数
    }));

    const fetchAiResponse = async (history, query) => {
        // 2. 添加AI正在思考中的消息
        const aiThinkingMessage = { text: '', sender: 'ai', thinking: true };
        setMessages((prevMessages) => [...prevMessages, aiThinkingMessage]);

        const requestBody = {
            history,
            query,
        };
        // 请求AI预测
        const apiRes = await axios.post(`${douzeroDemoUrl}/query`, requestBody, {
            headers: { 'Content-Type': 'application/json' },  // 设置请求头为 JSON
        });
        const data = apiRes.data;
        setMessages((prevMessages) => {
            const newMessages = [...prevMessages];
            // 更新思考状态为false，表示思考结束
            newMessages[newMessages.length - 1].thinking = false;
            return newMessages;
        });
        // const aiMessage = { text: , sender: 'ai', thinking: false };
        typeWriter(data.text);
    };
    const handleSendMessage = () => {
        if (message.trim()) {
            // 2. 构造新的 history 格式
            const formattedHistory = messages.map((msg) => ({
                role: msg.sender === 'ai' ? 'system' : 'user',
                content: msg.text,
            }));
            // 1. 将用户消息添加到列表中
            const userMessage = { text: message, sender: 'user', thinking: false };
            setMessages((prevMessages) => [...prevMessages, userMessage]);


            // 3. 模拟AI逐字回复
            fetchAiResponse(formattedHistory, message);

            setMessage(''); // 清空输入框
            inputRef.current.focus();  // 发送后聚焦输入框
        }
    };

    // 打字机效果逐字显示
    const typeWriter = (message) => {
        console.log(message);
        let i = 0;
        const interval = setInterval(() => {
            setMessages((prevMessages) => {
                const newMessages = [...prevMessages];
                newMessages[newMessages.length - 1].text = message.slice(0, i + 1); // 更新最后一条消息的文本
                return newMessages;
            });
            i++;
            if (i === message.length) {
                clearInterval(interval); // 清除定时器
            }
        }, 25); // 每个字之间的间隔时间（毫秒）
    };

    return (
        <div style={{
            position: 'relative',
            height: '90%',
            padding: '30px',
            backgroundColor: '#ffffff',
            boxShadow: '1px 2px 8px 2px rgba(0,0,0,0.2)',
            borderRadius: '16px',
        }}>
            <div style={{ height: '80%', overflowY: 'auto' }} ref={listRef}>
                <List
                    dataSource={messages}  // 渲染所有消息
                    renderItem={(msg, index) => (
                        <List.Item key={index} style={{
                            display: 'flex',
                            border: 'none',  // 去除边框
                            justifyContent: msg.sender === 'ai' ? 'flex-start' : 'flex-end',  // AI消息左对齐，用户消息右对齐
                            marginBottom: '12px',
                        }}>
                            {msg.sender === 'ai' ? (
                                // AI消息
                                <>
                                    <Avatar style={{ marginRight: '10px' }}
                                            src="https://joeschmoe.io/api/v1/random" /> {/* AI头像 */}
                                    <div style={{
                                        maxWidth: '60%',
                                        backgroundColor: '#e0f7fa',
                                        padding: '10px',
                                        borderRadius: '16px',
                                        wordBreak: 'break-word',
                                        textAlign: 'left',
                                    }}>
                                        {msg.thinking ? (
                                            <Spin size="small" tip="Thingking...">
                                                <div style={{ width: '80px', height: '26px' }}></div>
                                            </Spin>  // 显示加载图标
                                        ) : (
                                            <div
                                                dangerouslySetInnerHTML={{ __html: msg.text.replace(/\n/g, '<br />') }} />
                                        )}
                                    </div>
                                </>
                            ) : (
                                // 用户消息
                                <>
                                    <div style={{
                                        maxWidth: '60%',
                                        backgroundColor: '#f1f1f1',
                                        padding: '10px',
                                        borderRadius: '16px',
                                        wordBreak: 'break-word',
                                    }}>
                                        <div dangerouslySetInnerHTML={{ __html: msg.text.replace(/\n/g, '<br />') }} />
                                    </div>
                                    <Avatar style={{ marginLeft: '10px' }}
                                            src="https://joeschmoe.io/api/v1/random" /> {/* 用户头像 */}
                                </>
                            )}
                        </List.Item>
                    )}
                />
            </div>

            <div style={{
                position: 'absolute',
                bottom: '20px',
                left: '50%',
                transform: 'translateX(-50%)',
                width: '80%',
                maxWidth: '600px',
                padding: '10px 20px',
                backgroundColor: 'white',
                boxShadow: '0 2px 8px rgba(0,0,0,0.3)',
                borderRadius: '16px',
            }}>
                <Row align="middle" justify="space-between">
                    <Col span={22}>
                        <Input
                            ref={inputRef}
                            value={message}
                            onChange={(e) => setMessage(e.target.value)}
                            onPressEnter={handleSendMessage}
                            placeholder="询问任何问题"
                            style={{
                                borderRadius: '20px',
                                padding: '10px 20px',
                                width: '100%',
                                boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
                            }}
                        />
                    </Col>
                    <Col span={2} style={{ textAlign: 'right' }}>
                        <Space size="middle">
                            <Button icon={<SendOutlined />} shape="circle" onClick={handleSendMessage} />
                        </Space>
                    </Col>
                </Row>
            </div>
        </div>
    );
});

export default ChatBox;
