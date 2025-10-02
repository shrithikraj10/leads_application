import React from "react";

interface InputFieldProps {
  label: string;
  type?: string;
  value: string;
  onChange: (e: React.ChangeEvent<HTMLInputElement>) => void;
}

const InputField: React.FC<InputFieldProps> = ({ label, type = "text", value, onChange }) => {
  return (
    <div style={{ marginBottom: "10px" }}>
      <label>
        {label}:
        <input type={type} value={value} onChange={onChange} style={{ marginLeft: "5px" }} />
      </label>
    </div>
  );
};

export default InputField;
