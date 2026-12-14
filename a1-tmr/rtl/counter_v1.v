module counter_v1 #(parameter W = 32) (
    input wire clk,
    input wire rst,
    input wire en,
    output wire [W-1:0] count
);

    reg [W-1:0] q_a, q_b, q_c;

    always @(posedge clk) begin
        if (rst) begin
            q_a <= 0; q_b <= 0; q_c <= 0;
        end else if (en) begin
            q_a <= q_a + 1'b1;
            q_b <= q_b + 1'b1;
            q_c <= q_c + 1'b1;
        end
    end

    assign count = (q_a & q_b) | (q_a & q_c) | (q_b & q_c);
endmodule