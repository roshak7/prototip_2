import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';
import { Card } from 'antd';

const COLORS = ['#1890ff', '#52c41a', '#faad14', '#722ed1', '#eb2f96'];

interface CabinetTypeChartProps {
  data: { type: string; count: number }[];
}

export const CabinetTypeChart: React.FC<CabinetTypeChartProps> = ({ data }) => {
  return (
    <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
      <div style={{ height: 320 }}>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart 
            data={data}
            margin={{ top: 20, right: 30, left: 20, bottom: 5 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis 
              dataKey="type" 
              stroke="#595959"
              tick={{ fontSize: 12, fontWeight: 500 }}
              interval={0}
              height={60}
              tickFormatter={(value) => value.length > 15 ? `${value.substring(0, 12)}...` : value}
            />
            <YAxis 
              stroke="#595959"
              tick={{ fontSize: 12 }}
            />
            <Tooltip 
              contentStyle={{ 
                borderRadius: 8, 
                boxShadow: '0 2px 8px rgba(0,0,0,0.15)',
                border: 'none',
                background: '#fff'
              }}
              labelStyle={{ color: '#1a365d', fontWeight: 'bold' }}
              formatter={(value: number) => [`${value} шт`, 'Количество']}
            />
            <Legend 
              verticalAlign="top" 
              height={36}
              formatter={(value) => (
                <span style={{ color: '#595959', fontSize: 14 }}>{value}</span>
              )}
            />
            <Bar 
              dataKey="count" 
              radius={[8, 8, 0, 0]}
              barSize={40}
            >
              {data.map((entry, index) => (
                <Cell 
                  key={`cell-${index}`} 
                  fill={COLORS[index % COLORS.length]}
                  stroke="#fff"
                  strokeWidth={1}
                />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </Card>
  );
};