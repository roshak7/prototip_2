// frontend/src/pages/Login/Login.tsx
import React, { useState } from 'react';
import { Card, Form, Input, Button, message, Space } from 'antd';
import { UserOutlined, LockOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { useAuthStore } from '../../store/authStore';
import { LoginCredentials } from '../../types/auth';

export const Login: React.FC = () => {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const login = useAuthStore((state) => state.login);
  const navigate = useNavigate();

  const handleSubmit = async (values: LoginCredentials) => {
    setLoading(true);
    try {
      await login(values);
      message.success('Вход выполнен успешно!');
      navigate('/dashboard');
    } catch (error: any) {
      message.error(error.response?.data?.detail || 'Ошибка входа');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ 
      minHeight: '100vh', 
      display: 'flex', 
      alignItems: 'center', 
      justifyContent: 'center',
      background: '#f0f2f5'
    }}>
      <Card title="Вход в систему" style={{ width: 400 }}>
        <Form
          form={form}
          layout="vertical"
          onFinish={handleSubmit}
          initialValues={{
            username: 'admin',
            password: 'password123'
          }}
        >
          <Form.Item
            name="username"
            rules={[{ required: true, message: 'Введите имя пользователя' }]}
          >
            <Input prefix={<UserOutlined />} placeholder="Имя пользователя" />
          </Form.Item>

          <Form.Item
            name="password"
            rules={[{ required: true, message: 'Введите пароль' }]}
          >
            <Input.Password prefix={<LockOutlined />} placeholder="Пароль" />
          </Form.Item>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading} block>
              Войти
            </Button>
          </Form.Item>

          <Space direction="vertical" style={{ width: '100%' }}>
            <div style={{ fontSize: 12, color: '#999' }}>
              Тестовые учётные данные:
              <ul style={{ margin: '8px 0 0 20px', paddingLeft: 0 }}>
                <li>admin / password123 (Администратор)</li>
                <li>ivanov / password123 (Менеджер по продажам)</li>
                <li>petrov / password123 (Инженер-конструктор)</li>
              </ul>
            </div>
          </Space>
        </Form>
      </Card>
    </div>
  );
};