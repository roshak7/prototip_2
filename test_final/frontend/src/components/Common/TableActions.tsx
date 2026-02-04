// frontend/src/components/Common/TableActions.tsx
import React from 'react';
import { Space, Button } from 'antd';
import { EditOutlined, DeleteOutlined, EyeOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';

interface TableActionsProps {
  id: number;
  onView?: (id: number) => void;
  onEdit?: (id: number) => void;
  onDelete?: (id: number) => void;
  viewPath?: string;
  editPath?: string;
}

export const TableActions: React.FC<TableActionsProps> = ({
  id,
  onView,
  onEdit,
  onDelete,
  viewPath,
  editPath,
}) => {
  const navigate = useNavigate();

  const handleView = () => {
    if (onView) {
      onView(id);
    } else if (viewPath) {
      navigate(`${viewPath}/${id}`);
    }
  };

  const handleEdit = () => {
    if (onEdit) {
      onEdit(id);
    } else if (editPath) {
      navigate(`${editPath}/${id}/edit`);
    }
  };

  const handleDelete = () => {
    if (onDelete) {
      onDelete(id);
    }
  };

  return (
    <Space>
      <Button icon={<EyeOutlined />} onClick={handleView} />
      {onEdit && <Button icon={<EditOutlined />} onClick={handleEdit} />}
      {onDelete && <Button icon={<DeleteOutlined />} danger onClick={handleDelete} />}
    </Space>
  );
};