import javax.swing.*;

public class music_gui {

    public static void main(String[] args){
        JFrame frame = new JFrame("SpotD");
        frame.setSize(300,150);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLayout(null);
        frame.setLocationRelativeTo(null);

        JTextField textField = new JTextField();
        textField.setBounds(20,20,150,25);

        JButton button = new JButton("Search");
        button.setBounds(180,20,90,25);

        JLabel label = new JLabel("Hello");
        label.setBounds(20,60,250,25);

        button.addActionListener(e -> {
            String name = textField.getText();
            label.setText("Ouvindo agora: " + name);
        });

        frame.add(textField);
        frame.add(button);
        frame.add(label);

        frame.setVisible(true);
    }
}

//JButton A clickable button
//JCheckBox A box that can be checked/unchecked
//JRadioButton A radio button (usually in groups)
//JToggleButton A button that stays pressed
//JComboBox A drop-down list (like a select box)
//JTextField A single-line text input