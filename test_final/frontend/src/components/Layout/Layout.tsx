// frontend/src/components/Layout/Layout.tsx
import React from 'react';
import { Layout as AntLayout, Menu } from 'antd';
import {
  DashboardOutlined,
  FileTextOutlined,
  BuildOutlined,
  SafetyOutlined,
  ShoppingCartOutlined,
  ContainerOutlined,
  ToolOutlined,
  SettingOutlined,
  LogoutOutlined,
  UserOutlined,
} from '@ant-design/icons';
import { Outlet, useNavigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../../store/authStore';

const { Header, Sider, Content } = AntLayout;

const menuItems = [
  {
    key: '/dashboard',
    icon: <DashboardOutlined />,
    label: 'Дашборд',
  },
  {
    key: '/sections',
    icon: <FileTextOutlined />,
    label: 'Секции',
  },
  {
    key: '/cabinets',
    icon: <BuildOutlined />,
    label: 'Шкафы',
  },
  {
    key: '/nodes',
    icon: <SafetyOutlined />,
    label: 'Узлы',
  },
  {
    key: '/components',
    icon: <ToolOutlined />,
    label: 'Компоненты',
  },
  {
    key: '/contracts',
    icon: <FileTextOutlined />,
    label: 'Договоры и ЗЗИ',
  },
  {
    key: '/production',
    icon: <BuildOutlined />,
    label: 'Производство',
  },
  {
    key: '/quality',
    icon: <SafetyOutlined />,
    label: 'Контроль качества',
  },
  {
    key: '/procurement',
    icon: <ShoppingCartOutlined />,
    label: 'Закупки',
  },
  {
    key: '/warehouse',
    icon: <ContainerOutlined />,
    label: 'Склад',
  },
];

export const Layout: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const { user, logout } = useAuthStore();

  const handleMenuClick = ({ key }: { key: string }) => {
    navigate(key);
  };

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <AntLayout style={{ minHeight: '100vh' }}>
      <Sider theme="dark" collapsible>
        <div style={{ height: 64, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          <h2 style={{ color: 'white', margin: 0 }}>ЭТП</h2>
        </div>
        <Menu
          theme="dark"
          mode="inline"
          selectedKeys={[location.pathname]}
          items={menuItems}
          onClick={handleMenuClick}
        />
      </Sider>
      
      <AntLayout>
        <Header style={{ background: '#fff', padding: '0 24px', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <h2 style={{ margin: 0 }}>Система мониторинга ЭТП</h2>
          <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
            {user && (
              <>
                <span>{user.full_name}</span>
                <span style={{ color: '#999' }}>{user.role}</span>
                <LogoutOutlined onClick={handleLogout} style={{ fontSize: 20, cursor: 'pointer' }} />
              </>
            )}
          </div>
        </Header>
        
        <Content style={{ margin: 24, background: '#fff', padding: 24, minHeight: 280 }}>
          <Outlet />
        </Content>
      </AntLayout>
    </AntLayout>
  );
};