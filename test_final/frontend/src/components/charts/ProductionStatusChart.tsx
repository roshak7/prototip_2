import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip, Sector } from 'recharts';
import { Card } from 'antd';

const COLORS = ['#52c41a', '#faad14', '#ff4d4f'];

interface ProductionStatusChartProps {
  data: { name: string; value: number }[];
}

export const ProductionStatusChart: React.FC<ProductionStatusChartProps> = ({ data }) => {
  const renderActiveShape = (props: any) => {
    const { cx, cy, innerRadius, outerRadius, startAngle, endAngle, fill, payload, percent, value } = props;
    return (
      <g>
        <Sector
          cx={cx}
          cy={cy}
          innerRadius={innerRadius}
          outerRadius={outerRadius}
          startAngle={startAngle}
          endAngle={endAngle}
          fill={fill}
          stroke="#fff"
          strokeWidth={2}
        />
        <Sector
          cx={cx}
          cy={cy}
          startAngle={startAngle}
          endAngle={endAngle}
          innerRadius={outerRadius + 6}
          outerRadius={outerRadius + 10}
          fill={fill}
          stroke="#fff"
          strokeWidth={2}
        />
        <foreignObject x={cx - 50} y={cy - 30} width={100} height={60}>
          <div style={{ textAlign: 'center', color: '#1a365d', fontSize: 14 }}>
            <div style={{ fontSize: 24, fontWeight: 'bold' }}>{value}</div>
            <div>{payload.name}</div>
            <div style={{ fontSize: 12, opacity: 0.8 }}>{(percent * 100).toFixed(0)}%</div>
          </div>
        </foreignObject>
      </g>
    );
  };

  return (
    <Card style={{ borderRadius: 12, boxShadow: '0 4px 12px rgba(0,0,0,0.08)' }}>
      <div style={{ height: 320 }}>
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie
              activeIndex={0}
              activeShape={renderActiveShape}
              data={data}
              cx="50%"
              cy="50%"
              innerRadius={60}
              outerRadius={100}
              fill="#8884d8"
              paddingAngle={2}
              dataKey="value"
              stroke="#fff"
              strokeWidth={2}
            >
              {data.map((entry, index) => (
                <Cell 
                  key={`cell-${index}`} 
                  fill={COLORS[index % COLORS.length]} 
                  stroke="#fff"
                  strokeWidth={2}
                />
              ))}
            </Pie>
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
              verticalAlign="bottom" 
              height={36}
              formatter={(value) => (
                <span style={{ color: '#595959', fontSize: 14, marginLeft: 4 }}>{value}</span>
              )}
            />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </Card>
  );
};