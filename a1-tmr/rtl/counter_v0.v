// VO: plain 32-bit up-counter (no protection)

module counter_v0 #(parameter W=32) (
    input wire clk,
    input wire rst,
    input wire en,
    output wire [W-1:0] count
);

    reg [W-1:0] q;

    always @(posedge clk) begin
        if (rst) q <= {W{1'b0}};
        else if (en) q <= q+1'b1;
    end

    assign count = q;
endmodule